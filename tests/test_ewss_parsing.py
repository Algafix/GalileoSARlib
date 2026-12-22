import json
import sys
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from bitstring import BitArray

from auxiliary.EWM_aux import HAZARD_DETAILS, InternationalLibraryB
from auxiliary.ewss_parsing import CAMF_FIELDS, axis_length, parse_ewss_message

TUESDAY = datetime(2026, 12, 1, 12, 0, 0)

# Messages transmitted in April and July 2025, with an older format
MESSAGES_2025 = (
    '000002d00c4c115580115ddac0e858b2000b0000',
    '000006d00c4c115580115ddac0e858b2000b0001',
    '0000000b0c489c258085e24645d1969a00380001',
    '0000060b0c489c258085e24645d1969a00380001',
    '0000000b09bc9da521b3624345d19ab500100001',
    '0000040b09bc9da541b3624345d19ab500100000',
)

def build_message(**values) -> BitArray:
    """Builds a message from the integer value of its CAMF fields, the rest are 0."""
    camf = BitArray().join(BitArray(uint=values.get(name, 0), length=length) for name, length in CAMF_FIELDS)
    message = camf[:56] + '0b0000' + '0b0101' + camf[56:] + BitArray(length=30)
    message.set(message.count(True) % 2, 159)
    return message

def decode(reception=TUESDAY, **values) -> dict:
    return parse_ewss_message(build_message(**values), reception)['camf_subblock']


class TestRecordedMessages(unittest.TestCase):

    def test_messages_of_2026_12_01(self):
        with open(ROOT / 'tests' / 'ewss_2026_12_01.json') as fd:
            messages = json.load(fd)
        self.assertEqual(len(messages), 17)
        for expected in messages:
            with self.subTest(expected['data']):
                reception = datetime.strptime(expected['reception'], '%Y/%m/%d %H:%M:%S')
                camf = parse_ewss_message(BitArray(hex=expected['data']), reception)['camf_subblock']
                for key in ('type', 'country', 'onset', 'azimuth'):
                    self.assertEqual(camf[key]['value'], expected[key])
                self.assertEqual(camf['hazard']['raw_value'], expected['hazard_code'])
                self.assertAlmostEqual(camf['lat']['value'], expected['lat'], places=3)
                self.assertAlmostEqual(camf['lon']['value'], expected['lon'], places=3)
                self.assertAlmostEqual(camf['semi_major']['value'], expected['semi_major'], delta=0.1)
                self.assertAlmostEqual(camf['semi_minor']['value'], expected['semi_minor'], delta=0.1)

    def test_older_formats_are_not_decoded(self):
        for data in MESSAGES_2025:
            with self.subTest(data):
                self.assertEqual(parse_ewss_message(BitArray(hex=data), TUESDAY), {'format': {'name': 'Format', 'value': 'Unknown'}})


class TestFields(unittest.TestCase):

    def test_wrong_parity_is_not_decoded(self):
        message = build_message(type=1)
        message.invert(159)
        self.assertNotIn('camf_subblock', parse_ewss_message(message, TUESDAY))

    def test_onset_on_the_same_week(self):
        # Monday 00:02. For Galileo the Sunday already belongs to the next week
        self.assertEqual(decode(onset_tow=3)['onset']['value'], '2026/11/30 00:02')
        self.assertEqual(decode(reception=datetime(2026, 12, 6, 23, 59), onset_tow=3)['onset']['value'], '2026/11/30 00:02')
        self.assertEqual(decode(reception=datetime(2026, 12, 7), onset_tow=3)['onset']['value'], '2026/12/07 00:02')

    def test_onset_next_week(self):
        self.assertEqual(decode(onset_week=1, onset_tow=10080)['onset']['value'], '2026/12/13 23:59')

    def test_onset_without_time(self):
        self.assertEqual(decode(onset_tow=0)['onset']['value'], 'Not used')
        self.assertEqual(decode(onset_tow=10081)['onset']['value'], 'Reserved')

    def test_instructions(self):
        self.assertEqual(decode(library=0, instruction_b=0b11010)['instruction_b']['value'],
                         'Take the iodine tablets NOW according to the package insert.')
        self.assertEqual(decode(library=1, instruction_b=0b11010)['instruction_b']['value'],
                         'Defined by the country/region library')
        self.assertEqual(len(InternationalLibraryB), 32)

    def test_axis_length(self):
        # CAMF v1.2 Annex C, A14
        for code, length in ((0, 0.216), (1, 0.292), (11, 5.979), (16, 27.035), (30, 1848.727), (31, 2500)):
            self.assertAlmostEqual(axis_length(code), length, places=3)


class TestSpecificSettings(unittest.TestCase):

    def test_refined_ellipse(self):
        settings = decode(lat=2**15, lon=2**16, semi_major=1, settings_type=0, settings=0b100_010_100_100_000)['settings_subblock']
        self.assertAlmostEqual(settings['refined_lat']['value'], 0.001373 + 0.001373, places=5)
        self.assertAlmostEqual(settings['refined_lon']['value'], 0.001373 + 0.000687, places=5)
        self.assertAlmostEqual(settings['refined_semi_major']['value'], (0.216 + 0.292) / 2, places=3)
        self.assertAlmostEqual(settings['refined_semi_minor']['value'], 0.216 / 2, places=3)

    def test_hazard_centre(self):
        main = decode(lat=40000, lon=70000)
        settings = decode(lat=40000, lon=70000, settings_type=1, settings=0b0111111_1111111_0)['settings_subblock']
        self.assertAlmostEqual(settings['hazard_lat']['value'], main['lat']['value'] - 0.15625, places=5)
        self.assertAlmostEqual(settings['hazard_lon']['value'], main['lon']['value'] + 10, places=5)

    def test_secondary_ellipse(self):
        # Main ellipse on the equator pointing to the East. The secondary is at 2 semi-major axes, rotated 90 degrees (North)
        settings = decode(lat=2**15, lon=2**16, semi_major=16, semi_minor=11, azimuth=32, settings_type=2,
                          settings=0b10_000_01000_00111)['settings_subblock']
        self.assertAlmostEqual(settings['secondary_lat']['value'], 0.001373 + 2 * 27.035 / 111.3195, places=3)
        self.assertAlmostEqual(settings['secondary_lon']['value'], 0.001373, places=4)
        self.assertAlmostEqual(settings['secondary_semi_major']['value'], 27.035 / 4, places=2)
        self.assertEqual(abs(settings['secondary_azimuth']['value']), 90)
        self.assertEqual(settings['secondary_instruction']['value'], 'Avoid the danger area.')

    def test_hazard_details(self):
        earthquake = decode(hazard=0b0100100, settings_type=3, settings=0b0110_011_0100_1001)['settings_subblock']
        self.assertEqual([detail['value'] for detail in earthquake.values()], ['7.0-7.9 Major', '5 weak', 90, 30])
        typhoon = decode(hazard=0b1010010, settings_type=3, settings=0b111_1100_111_00000)['settings_subblock']
        self.assertEqual([detail['value'] for detail in typhoon.values()], ['Reserved', 'Beaufort 12. v > 118 km/h - Hurricane', '80 < p'])

    def test_hazard_without_details(self):
        self.assertEqual(decode(hazard=1, settings_type=3)['settings_subblock'], {})

    def test_hazard_details_tables(self):
        for hazard, details in HAZARD_DETAILS.items():
            with self.subTest(hazard.label):
                self.assertLessEqual(sum(length for _, _, length, _ in details), 15)
                for _, _, length, values in details:
                    self.assertLessEqual(len(values), 2**length)


if __name__ == '__main__':
    unittest.main()
