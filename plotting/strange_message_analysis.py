#
# Print the test messages with a Beacon ID starting with AAAAA, which is not a Cospas-Sarsat protocol
###########################################################################
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bitstring import BitArray
from auxiliary.protocol_parsing import convert_baudot
from auxiliar_plot import is_strange, load_messages, parse_input_file

msg_beaconid = {}
msg_tows = []
msg_code = {"Test Service": [], "Ack Service": [], 'Spare': []}

in_file = parse_input_file("Print the SAR messages with a Beacon ID starting with AAAAA")
sar_messages, _ = load_messages(in_file)

for sar_message in sar_messages:
    if is_strange(sar_message):

        msg_tows.append(sar_message["metadata"]["tow"])

        if sar_message["message_code"]["value"] == "TEST_SERVICE":
            msg_code['Test Service'].append(sar_message)
        elif sar_message["message_code"]["value"] == "ACK_SERVICE":
            msg_code['Ack Service'].append(sar_message)
        else:
            msg_code['Spare'].append(sar_message)

        beacon_id = sar_message['beacon_id']['raw_value']
        try:
            msg_beaconid[beacon_id] += 1
        except KeyError:
            msg_beaconid[beacon_id] = 1

        if 'ffffffff' in beacon_id:
            print(f"{sar_message['metadata']['utc']} - {beacon_id} - {BitArray(bin=sar_message['rlm_params']['raw_value']).hex}")

translated_names = []
for beaconid in msg_beaconid:
    translated_names.append(convert_baudot(BitArray(hex=beaconid[5:])[:-4]))

print(msg_beaconid)

print(translated_names)
print({k:len(v) for k,v in msg_code.items()})

for msg in msg_code["Ack Service"]:
    print(f"{msg['metadata']['utc']} - {msg['beacon_id']['raw_value']} - {BitArray(bin=msg['rlm_params']['raw_value']).hex}")





