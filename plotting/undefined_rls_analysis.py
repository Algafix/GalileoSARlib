#
# Summary of the SAR messages that could not be decoded correctly, the <name>_unknown.json file
# created by extract_sar_ewss.py -u. In the older <name>_unknown_protocols.json files, the ones
# with an unknown Beacon ID protocol.
###########################################################################
from auxiliar_plot import is_ewss, parse_input_file, read_json

in_file = parse_input_file("Summary of the SAR messages that could not be decoded correctly",
                           default='ENC25_DATA/ENC25_unknown_protocols.json', epilog=None)

undefined_rls_dict = {
    "SHORT_RLM": {
        "msg_dates": {},
        "msg_beacons": set(),
        "msg_codes": set()
    },
    "LONG_RLM": {
        "msg_dates": {},
        "msg_beacons": set(),
        "msg_codes": set()
    }
}

all_messages = read_json(in_file)
# This file can also have EWSS messages
all_long_json = [message for message in all_messages if not is_ewss(message)]
print(f"{len(all_messages) - len(all_long_json)} EWSS messages ignored")

for sar_message in all_long_json:

    rlm_dict =  undefined_rls_dict[sar_message["rlm_id"]["value"]]

    beacon_id = sar_message["beacon_id"]["raw_value"]
    rlm_dict["msg_beacons"].add(beacon_id)

    msg_code = sar_message["message_code"]["raw_value"]
    rlm_dict["msg_codes"].add(msg_code)

    date = sar_message["metadata"]["utc"].split()[0]
    if date not in rlm_dict["msg_dates"]:
        rlm_dict["msg_dates"][date] = 1
    else:
        rlm_dict["msg_dates"][date] += 1

print(undefined_rls_dict)
print(sum([v for v in undefined_rls_dict["SHORT_RLM"]["msg_dates"].values()]))
print(sum([v for v in undefined_rls_dict["LONG_RLM"]["msg_dates"].values()]))



