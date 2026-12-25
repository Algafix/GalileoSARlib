from io import TextIOWrapper
import json
from galileosarlib.sar_ewss_enums import MESSAGE_CODES


class ConsoleLogger:

    def __init__(self, skip_test=False, ewss_only=False):
        self.skip_test = skip_test
        self.ewss_only = ewss_only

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
        if self.ewss_only and message['message_code']['value'] != MESSAGE_CODES.EWSS.name:
            return

        if self.skip_test and message['message_code']['value'] == MESSAGE_CODES.TEST_SERVICE.name:
            return
        
        self._print_sar_ewss_message(message)


class FileLogger:

    def __init__(self, out_name: str, ewss_only=False, unknown_protocols=False):
        self.out_name = out_name
        self.ewss_only = ewss_only
        self.sar_file = open(f"{out_name}_sar.json", 'w')
        self.ewss_file = open(f"{out_name}_ewss.json", 'w')
        self.unknown_protocols_file = open(f"{out_name}_unknown_protocols.json", 'w') if unknown_protocols else None

    def _continous_json_file_writer(self, message: dict, file: TextIOWrapper):
        fpos = file.tell()
        if fpos == 0:
            file.write(f"[\n{json.dumps(message, indent=2)}\n]")
        else:
            file.seek(file.tell() - 2)
            file.write(f",\n{json.dumps(message, indent=2)}\n]")

    def log(self, message: dict):

        if message['message_code']['value'] == MESSAGE_CODES.EWSS.name:
            self._continous_json_file_writer(message, self.ewss_file)
            if self.ewss_only:
                return

        self._continous_json_file_writer(message, self.sar_file)
        if self.unknown_protocols_file and message['beacon_id_parsing_subblock']['protocol_code']['value'] == 'Unknown':
            self._continous_json_file_writer(message, self.unknown_protocols_file)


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
