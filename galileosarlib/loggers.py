from io import TextIOWrapper
import json
from galileosarlib.sar_ewss_enums import MESSAGE_CODES
from galileosarlib.unknown import unknown_reasons


class ConsoleLogger:

    def __init__(self, skip_test=False, ewss_only=False, sar_only=False):
        self.skip_test = skip_test
        self.ewss_only = ewss_only
        self.sar_only = sar_only

    def _print_sar_ewss_message(self, sar_message: dict, tab='\t'):
        for key, block in sar_message.items():
            if key == 'metadata':
                print(f"{block['utc']} - {block['wn']} {block['tow']} - SVID {block['svid']}")
            else:
                try:
                    if 'subblock' in key:
                        self._print_sar_ewss_message(block, tab+'\t')
                    elif 'value' in block and 'raw_value' in block:
                        print(f"{tab}{block['name']}: {block['value']} ({block['raw_value']})")
                    elif 'raw_value' in block:
                        print(f"{tab}{block['name']}: {block['raw_value']}")
                    elif 'value' in block:
                        print(f"{tab}{block['name']}: {block['value']}")
                except Exception:
                    print(f"{tab}{key}: None")

    def print(self, message: dict):
        is_ewss = message['message_code']['value'] == MESSAGE_CODES.EWSS.name

        if (self.ewss_only and not is_ewss) or (self.sar_only and is_ewss):
            return

        if self.skip_test and message['message_code']['value'] == MESSAGE_CODES.TEST_SERVICE.name:
            return
        
        self._print_sar_ewss_message(message)


class FileLogger:
    """
    Saves the SAR and the EWSS messages, each type in its own file, and optionally another file with
    a copy of the messages not decoded correctly. The files are a valid JSON list after each message.
    """

    EMPTY_LIST = '[\n]'

    def __init__(self, out_name: str, unknown=False):
        self.out_name = out_name
        self.sar_file = self._open('sar')
        self.ewss_file = self._open('ewss')
        self.unknown_file = self._open('unknown') if unknown else None

    def _open(self, name: str) -> TextIOWrapper:
        file = open(f"{self.out_name}_{name}.json", 'w')
        file.write(self.EMPTY_LIST)
        file.flush()
        return file

    def _continous_json_file_writer(self, message: dict, file: TextIOWrapper):
        fpos = file.tell()
        separator = '' if fpos == len(self.EMPTY_LIST) else ','
        file.seek(fpos - 2)
        file.write(f"{separator}\n{json.dumps(message, indent=2)}\n]")
        file.flush()

    def log(self, message: dict):

        if message['message_code']['value'] == MESSAGE_CODES.EWSS.name:
            self._continous_json_file_writer(message, self.ewss_file)
        else:
            self._continous_json_file_writer(message, self.sar_file)

        if self.unknown_file and (reasons := unknown_reasons(message)):
            self._continous_json_file_writer({'unknown_reasons': reasons, **message}, self.unknown_file)

    def close(self):
        for file in (self.sar_file, self.ewss_file, self.unknown_file):
            if file:
                file.close()


class LiveLogger:
    """
    Idea:
    Keep in memory a dictionary with the latest X SAR messages, X EWSS messages, count of each message type, unknown, errors, active EWSS, etc.
    Maybe reset every day or week, or also keep "since started" statistics.
    Simplify the json format for web reading.
    TBD more things
    """

    def __init__():
        pass
