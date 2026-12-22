import argparse
import json
import os
from copy import deepcopy
from bitstring import BitArray

from input_modules.input_sbf import SBF
from input_modules.base_class import SARFormat
from auxiliary.protocol_parsing import parse_beacon_id
from auxiliary.ewss_parsing import parse_ewss_message
from auxiliary.aux_classes import RLM, MESSAGE_CODES, GST
from auxiliary.json_templates import print_sar_message, BASE_SAR_MESSAGE, BASE_EWSS_MESSAGE

EWSS_MESSAGE_CODE = '0101'

class MessageAssembler:
    """
    Joins the SAR/EWSS field of consecutive pages from one satellite into complete messages.
    """

    def __init__(self, svid: int) -> None:
        self.current_message = BitArray()
        self.rlm_id = RLM(0)
        self.start_gst = GST(wn=0, tow=0)
        self.last_gst = GST(wn=0, tow=0)
        self.svid = svid

    def _start_message(self, sar_data: SARFormat):
        self.current_message.clear()
        self.rlm_id = sar_data.rlm_id
        self.start_gst = sar_data.gst
        self.last_gst = sar_data.gst
        self.current_message.append(sar_data.rlm_data)

    def _is_sync(self, sar_data: SARFormat) -> bool:
        return (sar_data.gst == self.last_gst + 2) and (sar_data.rlm_id == self.rlm_id)

    def _is_complete(self):
        return (self.rlm_id == RLM.SHORT_RLM and len(self.current_message) == 80 or 
                self.rlm_id == RLM.LONG_RLM and len(self.current_message) == 160)

    def _is_ewss(self) -> bool:
        return self.rlm_id == RLM.LONG_RLM and self.current_message[60:64].bin == EWSS_MESSAGE_CODE

    def new_sar_data(self, sar_data: SARFormat):

        if sar_data.start_bit:
            self._start_message(sar_data)
            return None
        if not self._is_sync(sar_data):
            return None

        self.current_message.append(sar_data.rlm_data)
        self.last_gst = sar_data.gst

        if self._is_complete():
            if self._is_ewss():
                return self._parse_EWSS_message()
            return self._parse_SAR_message()

    def _fill_metadata(self, message_dict: dict):
        message_dict['metadata']['wn'] = self.start_gst.wn
        message_dict['metadata']['tow'] = self.start_gst.tow
        message_dict['metadata']['utc'] = self.start_gst.utc.strftime('%Y/%m/%d %H:%M:%S')
        message_dict['metadata']['svid'] = f"{self.svid:02d}"

    def _parse_EWSS_message(self):

        ewss_message_dict = deepcopy(BASE_EWSS_MESSAGE)
        self._fill_metadata(ewss_message_dict)
        ewss_message_dict['message_code']['value'] = 'EWSS'
        ewss_message_dict['message_code']['raw_value'] = EWSS_MESSAGE_CODE
        ewss_message_dict['ewss_data']['raw_value'] = self.current_message.hex
        ewss_message_dict.update(parse_ewss_message(self.current_message, self.start_gst.utc))

        return ewss_message_dict

    def _parse_SAR_message(self):

        beacon_id = self.current_message[:60]
        message_code = MESSAGE_CODES(self.current_message[60:64].bin)
        SRLM_params = self.current_message[64:]

        sar_message_dict = deepcopy(BASE_SAR_MESSAGE)
        self._fill_metadata(sar_message_dict)
        sar_message_dict['rlm_id']['value'] = self.rlm_id.name
        sar_message_dict['rlm_id']['raw_value'] = self.rlm_id.value
        sar_message_dict['beacon_id']['raw_value'] = beacon_id.hex
        sar_message_dict['message_code']['value'] = message_code.name
        sar_message_dict['message_code']['raw_value'] = self.current_message[60:64].bin
        sar_message_dict['rlm_params']['raw_value'] = SRLM_params.bin
        sar_message_dict['parity']['value'] = 'OK' if self.current_message.count(True) % 2 == 0 else 'FAILED'
        sar_message_dict['parity']['raw_value'] = self.current_message[-1:].bin

        sar_message_dict['beacon_id_parsing_subblock'] = parse_beacon_id(beacon_id)

        return sar_message_dict


def parse_arguments():
    parser = argparse.ArgumentParser(description='Parse the Galileo I/NAV message for E1-B to extract the SAR return link messages and the EWSS messages.')
    parser.add_argument('in_file', nargs='?', default='24_hours.sbf')
    parser.add_argument('out_file', nargs='?',
                        help="base name of the output files <out_file>_sar.json and <out_file>_ewss.json (default: in_file without its extension)")
    parser.add_argument('-s', '--skip-test', action='store_true', help="don't show the SAR Test Service messages")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('-e', '--ewss-only', action='store_true', help="extract only the EWSS messages, the SAR file is not created")
    mode.add_argument('-u', '--unknown-protocols', action='store_true', help="create different file with all the unknown protocols")
    return parser.parse_args()


def save_json(messages: list, filename: str):
    with open(filename, 'w') as fd:
        json.dump(messages, fd, indent=2)
    print(f"{len(messages)} messages saved in {filename}")


def main():

    args = parse_arguments()
    out_name = os.path.splitext(args.out_file or args.in_file)[0]

    assembler_by_svid = [MessageAssembler(svid) for svid in range(37)]
    sar_messages = []
    unknown_protocol_sar_messages = []
    ewss_messages = []

    for sar_data in SBF(args.in_file):

        if not sar_data.is_nominal_page:
            continue

        message = assembler_by_svid[sar_data.svid].new_sar_data(sar_data)

        if message is None:
            continue

        if message['message_code']['value'] == 'EWSS':
            ewss_messages.append(message)
            print_sar_message(message)
            continue

        if args.ewss_only:
            continue

        sar_messages.append(message)
        if args.skip_test and message['message_code']['value'] == MESSAGE_CODES.TEST_SERVICE.name:
            continue
        if args.unknown_protocols and message['beacon_id_parsing_subblock']['protocol_code']['value'] == 'Unknown':
            unknown_protocol_sar_messages.append(message)
        print_sar_message(message)

    if not args.ewss_only:
        save_json(sar_messages, f"{out_name}_sar.json")
    if args.unknown_protocols:
        save_json(unknown_protocol_sar_messages, f"{out_name}_unknown_protocols.json")
    save_json(ewss_messages, f"{out_name}_ewss.json")


if __name__ == '__main__':
    main()
