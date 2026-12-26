"""
Tests from the SBF file to the output files. The fixture has two moments of the recording of 2026/12/01:
an alert that changes from Update to All Clear, and a message with its first page replaced by a spare one.

If the output changes on purpose, save the new one with: python3 -m tests.test_reader_and_files
"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from bitstring import BitArray

from galileosarlib import cli
from galileosarlib.gst import GST
from galileosarlib.loggers import ConsoleLogger, FileLogger
from galileosarlib.sar_ewss_enums import RLM
from galileosarlib.sbf import SBF, SarPage
from galileosarlib.unknown import unknown_reasons

DATA = Path(__file__).resolve().parent / 'data'
FIXTURE, GOLDEN = DATA / 'fixture.sbf', DATA / 'golden.json'

SPAIN = f"{224:010b}"
ORBITOGRAPHY = '1' + SPAIN + '000'
EWSS_MESSAGE = '4941aa830e200005bdfe8137da8e03d000000000'
EWSS_OLD_FORMAT = '000002d00c4c115580115ddac0e858b2000b0000'


def assemble(bits: BitArray, rlm_id=RLM.SHORT_RLM) -> dict:
    """Sends the bits to the assembler in pages of 20 bits"""
    assembler, message = cli.MessageAssembler(5), None
    for i, data in enumerate(bits.cut(20)):
        message = assembler.new_sar_data(SarPage(5, GST(wn=2447, tow=1001 + 2 * i), i == 0, rlm_id, data))
    return message

def short_rlm(beacon_id: str, message_code='1111', even_parity=True) -> dict:
    """The Beacon ID is the start of its bits, the rest are 0"""
    bits = BitArray(bin=beacon_id.ljust(60, '0') + message_code + '0' * 16)
    bits.set(bits.count(True) % 2 == even_parity, 79)
    return assemble(bits)

def long_rlm(hex_message: str) -> dict:
    return assemble(BitArray(hex=hex_message), RLM.LONG_RLM)

def run_cli(*options) -> tuple[dict, str]:
    """Runs the complete program with the fixture. Returns the content of the files and what is printed."""
    with tempfile.TemporaryDirectory() as folder:
        console = io.StringIO()
        with mock.patch.object(sys, 'argv', ['galileosar', str(FIXTURE), f"{folder}/out", *options]):
            with contextlib.redirect_stdout(console):
                cli.main()
        files = {path.stem.removeprefix('out_'): json.loads(path.read_text()) for path in Path(folder).iterdir()}
    return files, console.getvalue()

def is_ewss(message: dict) -> bool:
    return message['message_code']['value'] == 'EWSS'


class TestCompleteProgram(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.golden = json.loads(GOLDEN.read_text())

    def test_output_has_not_changed(self):
        files, _ = run_cli()
        self.assertEqual(files, self.golden)

    def test_all_the_satellites_are_read(self):
        svids = {page.svid for page in SBF(FIXTURE)}
        self.assertTrue(any(svid > 27 for svid in svids))
        self.assertTrue(svids <= set(range(1, 37)))

    def test_each_file_has_only_its_type(self):
        files, _ = run_cli()
        self.assertTrue(files['sar'] and files['ewss'])
        self.assertFalse(any(is_ewss(message) for message in files['sar']))
        self.assertTrue(all(is_ewss(message) for message in files['ewss']))

    def test_console_options_do_not_change_the_files(self):
        for options in (['-t'], ['-e'], ['-s'], ['-t', '-s'], ['-t', '-e']):
            with self.subTest(options):
                self.assertEqual(run_cli(*options)[0], self.golden)

    def test_unknown_file(self):
        files, _ = run_cli('-u')
        unknown = files.pop('unknown')
        self.assertEqual(files, self.golden)
        self.assertEqual([message['beacon_id']['raw_value'] for message in unknown], ['aaaaad2d630f0a0'])
        self.assertEqual(unknown[0]['unknown_reasons'], ['First page replaced by a spare page'])


class TestConsole(unittest.TestCase):

    def printed(self, **options) -> list[str]:
        messages = {'test': short_rlm(ORBITOGRAPHY), 'ack': short_rlm(ORBITOGRAPHY, '0001'), 'ewss': long_rlm(EWSS_MESSAGE)}
        printed = []
        for name, message in messages.items():
            with contextlib.redirect_stdout(io.StringIO()) as console:
                ConsoleLogger(**options).print(message)
            if console.getvalue():
                printed.append(name)
        return printed

    def test_options(self):
        for options, expected in (({}, ['test', 'ack', 'ewss']),
                                  ({'skip_test': True}, ['ack', 'ewss']),
                                  ({'ewss_only': True}, ['ewss']),
                                  ({'sar_only': True}, ['test', 'ack']),
                                  ({'sar_only': True, 'skip_test': True}, ['ack'])):
            with self.subTest(options):
                self.assertEqual(self.printed(**options), expected)

    def test_ewss_only_and_sar_only_are_not_compatible(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            run_cli('-e', '-s')


class TestFileLogger(unittest.TestCase):

    def test_files_are_valid_after_each_message(self):
        with tempfile.TemporaryDirectory() as folder:
            logger = FileLogger(f"{folder}/x", unknown=True)
            self.addCleanup(logger.close)
            for expected in range(4):
                for name in ('sar', 'ewss', 'unknown'):
                    messages = json.loads(Path(folder, f"x_{name}.json").read_text())
                    self.assertEqual(len(messages), expected)
                logger.log(short_rlm(ORBITOGRAPHY))
                logger.log(long_rlm(EWSS_OLD_FORMAT))


class TestUnknown(unittest.TestCase):

    def test_decoded_messages(self):
        self.assertEqual(unknown_reasons(short_rlm(ORBITOGRAPHY)), [])
        self.assertEqual(unknown_reasons(long_rlm(EWSS_MESSAGE)), [])

    def test_reasons(self):
        for name, message, expected in (
                ('parity', short_rlm(ORBITOGRAPHY, even_parity=False), ['Wrong parity']),
                ('spare code', short_rlm(ORBITOGRAPHY, '0011'), ['Spare message code']),
                ('protocol', short_rlm('1' + SPAIN + '111'), ['Beacon ID protocol unknown']),
                ('not implemented', short_rlm('0' + SPAIN + '1110'), ['Beacon ID protocol not decoded']),
                ('two reasons', short_rlm('1' + SPAIN + '111', '0011'), ['Spare message code', 'Beacon ID protocol unknown']),
                ('EWSS format', long_rlm(EWSS_OLD_FORMAT), ['EWSS format unknown'])):
            with self.subTest(name):
                self.assertEqual(unknown_reasons(message), expected)

    def test_short_rlm_with_the_ewss_code(self):
        for even_parity in (True, False):
            message = short_rlm(ORBITOGRAPHY, '0101', even_parity)
            self.assertTrue(is_ewss(message))
            self.assertEqual(message['format']['value'], 'Unknown')
            self.assertEqual(unknown_reasons(message), ['EWSS format unknown'])


if __name__ == '__main__':
    GOLDEN.write_text(json.dumps(run_cli()[0], indent=1) + '\n')
