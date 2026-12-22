#
# Plot statistical information about the messages received:
# - SAR/EWSS field usage by RLM type (SHORT, LONG) and by service (TEST_SERVICE, ACK_SERVICE, SPARE, EWSS...)
# - SAR messages by protocol type (Orbitography, RLS Location...)
# - Protocols in the Test and Acknowledgement services
# - Test messages with a Beacon ID starting with AAAAA
###########################################################################
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt

from bitstring import BitArray
from auxiliary.protocol_parsing import convert_baudot
from auxiliar_plot import is_ewss, is_strange, load_messages, nested_pie_colors, parse_input_file, reception_period


def count(counter: dict, key):
    counter[key] = counter.get(key, 0) + 1

def non_zero(counter: dict) -> dict:
    return {key: value for key, value in counter.items() if value}

def pie(ax, counter: dict, title: str, **kwargs):
    """Pie chart of a {label: count} dict, or a note if it is empty"""
    counter = non_zero(counter)
    ax.set_title(title)
    if counter:
        ax.pie(counter.values(), labels=counter.keys(), autopct='%1.1f%%', **kwargs)
    else:
        ax.text(0.5, 0.5, 'No messages', ha='center', va='center')
        ax.axis('off')

def service_name(message: dict) -> str:
    if is_ewss(message):
        return 'EWSS'
    if message['message_code']['value'] == 'SPARE':
        return f"SPARE {message['message_code']['raw_value']}"
    return message['message_code']['value']


in_file = parse_input_file("Statistics of the SAR and EWSS messages")
sar_messages, ewss_messages = load_messages(in_file)

rlm_types = {'SHORT': {}, 'LONG': {}}   # {RLM type: {service: count}}, SAR and EWSS
sar_protocols = {}                      # {protocol: count}, SAR only
protocols_by_service = {}               # {service: {protocol: count}}, SAR only
strange_messages = {}                   # {text in the Beacon ID: count}

################################
# Usage of the SAR/EWSS field

for message in sar_messages + ewss_messages:
    rlm_type = 'LONG' if is_ewss(message) or message['rlm_id']['value'] == 'LONG_RLM' else 'SHORT'
    count(rlm_types[rlm_type], service_name(message))

################################
# Protocols of the SAR messages

for message in sar_messages:

    # Some strange test messages, their Beacon ID is not a protocol
    if is_strange(message):
        beacon_id = message['beacon_id']['raw_value']
        count(strange_messages, convert_baudot(BitArray(hex=beacon_id[5:])[:-4]))
        continue

    protocol = message['beacon_id_parsing_subblock']['protocol_code']['value']
    count(sar_protocols, protocol)
    count(protocols_by_service.setdefault(service_name(message), {}), protocol)

print(rlm_types)
print(protocols_by_service)

################################
# SAR/EWSS field usage by RLM type and service

rlm_types = {name: services for name, services in rlm_types.items() if services}
services = {}
for rlm_type in rlm_types.values():
    for service, value in rlm_type.items():
        services[service] = services.get(service, 0) + value

fig, axs = plt.subplots(1, 2, figsize=(9,5))
fig.suptitle(f"SAR/EWSS messages received {reception_period(sar_messages + ewss_messages)}")
pie(axs[0], {name: sum(rlm_type.values()) for name, rlm_type in rlm_types.items()}, 'by RLM type', textprops={'fontsize': 12})
pie(axs[1], services, 'by service', textprops={'fontsize': 12})
plt.tight_layout()

plt.figure()
plt.title(f"RLM Types")
outer_colors, inner_colors = nested_pie_colors([len(rlm_type) for rlm_type in rlm_types.values()])
size = 0.3
plt.pie(
    [sum(rlm_type.values()) for rlm_type in rlm_types.values()],
    labels=rlm_types.keys(),
    colors=outer_colors,
    radius=1,
    autopct='%1.1f%%',
    pctdistance=0.85,
    wedgeprops=dict(width=size, edgecolor='w')
)
plt.pie(
    [value for rlm_type in rlm_types.values() for value in rlm_type.values()],
    labels=[service for rlm_type in rlm_types.values() for service in rlm_type],
    colors=inner_colors,
    radius=1-size,
    autopct='%1.1f%%',
    wedgeprops=dict(width=size, edgecolor='w'),
    labeldistance=0.2,
    pctdistance=0.85,
    rotatelabels=True,
)
plt.tight_layout()

################################
# Protocols in the Test and Acknowledgement services

fig, axs = plt.subplots(1, 2, figsize=(9,5))
fig.suptitle(f"SAR messages received by message type")
for ax, service in zip(axs, ('TEST_SERVICE', 'ACK_SERVICE')):
    pie(ax, protocols_by_service.get(service, {}), f'Protocols in {service.replace("_", " ")}')
plt.tight_layout()

################################

plt.figure()
pie(plt.gca(), sar_protocols, f"SAR messages received by protocol type")
plt.tight_layout()

################################

if strange_messages:
    plt.figure()
    plt.title(f"Strange messages with Beacon ID starting with: AAAAA")
    plt.bar(strange_messages.keys(), strange_messages.values())
    plt.tight_layout()

plt.show()
