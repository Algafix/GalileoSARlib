#
# RLS Location Protocol messages by beacon type and registration country
###########################################################################
import sys

import matplotlib.pyplot as plt

from auxiliar_plot import is_strange, load_messages, nested_pie_colors, parse_input_file, reception_period

THRESHOLD = 5  # percent, smaller wedges are not labelled

in_file = parse_input_file("RLS Location Protocol messages by beacon type and registration country")
sar_messages, _ = load_messages(in_file)

rls_beacon_types = {}
rls_location_prot_by_country_code = {}


for sar_message in sar_messages:

    if is_strange(sar_message):
        continue

    if sar_message['beacon_id_parsing_subblock']['protocol_code']['value'] == 'RLS Location Protocol':
        beacon_type = sar_message['beacon_id_parsing_subblock']['beacon_type']['value']
        country_code = sar_message['beacon_id_parsing_subblock']['country_code']['value']
        if beacon_type not in rls_beacon_types:
            rls_beacon_types[beacon_type] = {}
        if country_code not in rls_beacon_types[beacon_type]:
            rls_beacon_types[beacon_type][country_code] = 0
        if country_code not in rls_location_prot_by_country_code:
            rls_location_prot_by_country_code[country_code] = 0
        rls_beacon_types[beacon_type][country_code] += 1
        rls_location_prot_by_country_code[country_code] += 1

if not rls_location_prot_by_country_code:
    sys.exit("There are no RLS Location Protocol messages")

period = reception_period(sar_messages)

################################
################################

plt.figure()
plt.title(f"RLS Location Protocol messages received by beacon type\n{period}")
plt.pie(
    [sum(countries.values()) for countries in rls_beacon_types.values()], 
    labels=rls_beacon_types.keys(), 
    autopct='%1.1f%%',
    textprops={'fontsize': 14}
)
plt.tight_layout()

################################

sorted_items = sorted(rls_location_prot_by_country_code.items(), key=lambda item: item[1], reverse=True)
labels, sizes = zip(*sorted_items)
total = sum(sizes)
filtered_labels = [
    label if (value / total * 100) >= THRESHOLD else ''
    for label, value in zip(labels, sizes)
]
def autopct_format(pct):
    return f'{pct:.1f}%' if pct >= THRESHOLD else ''

plt.figure()
plt.title(f"RLS Location Protocol messages received by registration country\n{period}")
plt.pie(
    sizes, 
    labels=filtered_labels,
    autopct=autopct_format,
    textprops={'fontsize': 15}
)


################################

plt.figure()
plt.title(f"RLS Location Protocol messages received by beacon type and country\n{period}")

outer_colors, inner_colors = nested_pie_colors([len(countries) for countries in rls_beacon_types.values()])
size = 0.3

total_rls_beacon_types = [sum(countries.values()) for countries in rls_beacon_types.values()]

plt.pie(
    total_rls_beacon_types,
    labels=rls_beacon_types.keys(),
    colors=outer_colors,
    radius=1,
    autopct='%1.1f%%',
    pctdistance=0.85,
    wedgeprops=dict(width=size, edgecolor='w'),
    textprops={'fontsize': 13}
)

values = [value for countries in rls_beacon_types.values() for value in countries.values()]
labels = [country for countries in rls_beacon_types.values() for country in countries.keys()]
total = sum(values)
filtered_labels = [label if value / total * 100 >= THRESHOLD else '' for value, label in zip(values, labels)]

plt.pie(
    values,
    labels=filtered_labels,
    colors=inner_colors,
    radius=1-size,
    wedgeprops=dict(width=size, edgecolor='w'),
    labeldistance=0.3,
    rotatelabels=True,
    textprops={'fontsize': 13}
)
#plt.tight_layout()

plt.show()
