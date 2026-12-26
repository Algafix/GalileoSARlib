#
# Transmission time of the messages in the SAR/EWSS field, by type of message:
# EWSS, SAR spare message codes, and SAR Test/Acknowledgement Service by Beacon ID protocol
###########################################################################
import numpy as np
import matplotlib.pyplot as plt

from auxiliar_plot import (ALL_GAL_SATS, MAX_GAL_SATS, load_messages, message_type, message_type_colors, parse_input_file,
                           reception_period, plot_heatmat_mgs_offset, plot_histogram_msg_offset)

in_file = parse_input_file("Transmission time of the SAR and EWSS messages within the minute")
sar_messages, ewss_messages = load_messages(in_file)
all_messages = sar_messages + ewss_messages

# {message type: {svid: [tow]}}
tows_by_type: dict[str, dict[int, list]] = {}

for message in all_messages:
    svid = int(message['metadata']['svid'])
    tow = message['metadata']['tow']
    by_svid = tows_by_type.setdefault(message_type(message), {svid: [] for svid in ALL_GAL_SATS})
    by_svid[svid].append(tow)

# Most frequent types first
tows_by_type = dict(sorted(tows_by_type.items(), key=lambda item: -sum(len(tows) for tows in item[1].values())))

################################
# Usage of the SAR/EWSS field by all the messages

plt.figure(figsize=(9,6))
plt.title(f"SAR/EWSS messages {reception_period(all_messages)}")
plt.xlabel("Transmission time of the first page of the message (s)")
plt.ylabel("Number of messages")
seconds = np.arange(1, 60, 2)
bottom = np.zeros(len(seconds))
colors = message_type_colors(tows_by_type)
for name, by_svid in tows_by_type.items():
    counts = np.bincount([tow % 60 for tows in by_svid.values() for tow in tows], minlength=60)[seconds]
    plt.bar([str(second) for second in seconds], counts, bottom=bottom, label=name, color=colors[name])
    bottom += counts
plt.legend()
plt.tight_layout()

################################
# Each type of message

for name, by_svid in tows_by_type.items():
    plot_histogram_msg_offset(by_svid, f"{name} - Transmission time offset within 2 subframes period")
    plot_heatmat_mgs_offset(by_svid.values(),
                            MAX_GAL_SATS,
                            [str(svid) for svid in ALL_GAL_SATS],
                            "SVID",
                            f"{name} - Transmission time in 60 seconds modulus",
                            f"Caption: rows normalised to the most frequent second of each satellite. {in_file}",
                            log_norm=True)

# Check if the reason for deviation in Orbitography is the transmission of a RLM Location in the same minute
# Orb23_RLS = 0
# Orb23_noRLS = 0
# noOrb23_RLS = 0
# noOrb23_noRLS = 0

# for svid, orb_tows in tows_by_type['Orbitography Protocol'].items():
#     if svid in [11, 12]:
#         continue

#     for tow in orb_tows:
#         tow_mod60 = tow % 60
#         tow_range = range(tow - tow_mod60, tow - tow_mod60 + 60)
#         if tow_mod60 == 23:
#             if any([1 for rls_tow in tows_by_type['RLS Location Protocol'][svid] if rls_tow in tow_range]):
#                 Orb23_RLS += 1
#             else:
#                 Orb23_noRLS += 1
#         else:
#             if any([1 for rls_tow in tows_by_type['RLS Location Protocol'][svid] if rls_tow in tow_range]):
#                 noOrb23_RLS += 1
#             else:
#                 noOrb23_noRLS += 1

# print(f"""
# Orbito at 23, RLS same 60 seconds: {Orb23_RLS}
# Orbito at 23, no RLS same 60 seconds: {Orb23_noRLS}
# No Orbito at 23, RLS same 60 seconds: {noOrb23_RLS}
# No Orbito at 23, no RLS same 60 seconds: {noOrb23_noRLS}      
# """)


plt.show()
