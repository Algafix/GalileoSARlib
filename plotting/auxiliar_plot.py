import argparse
import json
import sys
from copy import copy
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = ROOT / 'raw_data' / 'sept100.json'

MAX_GAL_SATS = 36
ALL_GAL_SATS = np.arange(1, MAX_GAL_SATS+1)

EWSS_MESSAGE_CODE = '0101'
# Test messages with a Beacon ID that is not a Cospas-Sarsat protocol, see strange_message_analysis.py
STRANGE_BEACON_PREFIX = 'aaaaa'

INPUT_HELP = """
The input can be the output of extract_sar_ewss.py: <name>_sar.json, <name>_ewss.json or just <name>,
and both files are loaded. Any other json file is read as the output of the older extract_sar.py,
where the EWSS messages were saved as long RLM with message code 0101 together with the SAR messages.
"""

######################################################################
# Input

def parse_input_file(description: str, default=DEFAULT_INPUT, epilog=INPUT_HELP) -> str:
    parser = argparse.ArgumentParser(description=description, epilog=epilog)
    parser.add_argument('in_file', nargs='?', default=str(default), help="(default: %(default)s)")
    return parser.parse_args().in_file

def read_json(path) -> list:
    with open(path, 'r') as fd:
        text = fd.read()
    if text.startswith('version https://git-lfs'):
        sys.exit(f"{path} is a Git LFS pointer, download the file with 'git lfs pull'")
    return json.loads(text)

def is_ewss(message: dict) -> bool:
    message_code = message['message_code']
    if message_code.get('value') == 'EWSS':
        return True
    # Files from the older extract_sar.py
    return message.get('rlm_id', {}).get('value') == 'LONG_RLM' and message_code.get('raw_value') == EWSS_MESSAGE_CODE

def is_strange(message: dict) -> bool:
    return message['beacon_id']['raw_value'].startswith(STRANGE_BEACON_PREFIX)

def load_messages(path) -> tuple[list, list]:
    """Returns the SAR messages and the EWSS messages, see INPUT_HELP. Exits if there are no messages."""
    sar_messages, ewss_messages = _load_messages(str(path))
    if not sar_messages and not ewss_messages:
        sys.exit(f"There are no messages in {path}")
    return sar_messages, ewss_messages

def _load_messages(name: str) -> tuple[list, list]:
    for suffix in ('_sar.json', '_ewss.json'):
        if name.endswith(suffix):
            base = name[:-len(suffix)]
            break
    else:
        if Path(name).suffix == '.json':
            messages = read_json(name)
            sar_messages = [message for message in messages if not is_ewss(message)]
            ewss_messages = [message for message in messages if is_ewss(message)]
            print(f"{len(sar_messages)} SAR and {len(ewss_messages)} EWSS messages loaded from {name}")
            return sar_messages, ewss_messages
        base = str(Path(name).with_suffix(''))

    sar_file, ewss_file = Path(f"{base}_sar.json"), Path(f"{base}_ewss.json")
    if not sar_file.exists() and not ewss_file.exists():
        sys.exit(f"Neither {sar_file} nor {ewss_file} exist")
    sar_messages = read_json(sar_file) if sar_file.exists() else []
    ewss_messages = read_json(ewss_file) if ewss_file.exists() else []
    print(f"{len(sar_messages)} SAR messages loaded from {sar_file}, {len(ewss_messages)} EWSS messages from {ewss_file}")
    return sar_messages, ewss_messages

def message_type(message: dict) -> str:
    """Type of message for the analysis of the SAR/EWSS field usage"""
    if is_ewss(message):
        return 'EWSS'
    if is_strange(message):
        return 'Beacon ID AAAAA'
    message_code = message['message_code']['raw_value']
    if message['rlm_id']['value'] == 'LONG_RLM':
        return f"Long RLM code {message_code}"
    if message['message_code']['value'] == 'SPARE':
        return f"Spare code {message_code}"
    return message['beacon_id_parsing_subblock']['protocol_code']['value']

def reception_period(messages: list) -> str:
    dates = sorted({message['metadata']['utc'].split()[0] for message in messages})
    if not dates:
        return 'no messages'
    if len(dates) == 1:
        return f"on {dates[0]}"
    return f"from {dates[0]} to {dates[-1]} ({len(dates)} days with messages)"

######################################################################
# Plots

# Same colour for each type of message in all the plots, the other types use the remaining colours
MESSAGE_TYPE_COLORS = {
    'EWSS': 'tab:blue',
    'Orbitography Protocol': 'tab:orange',
    'RLS Location Protocol': 'tab:green',
    'Beacon ID AAAAA': 'tab:red',
    'Second Generation Beacon': 'tab:purple',
}
OTHER_COLORS = ['tab:brown', 'tab:pink', 'tab:gray', 'tab:olive', 'tab:cyan']

def message_type_colors(names) -> dict:
    other_colors = iter(OTHER_COLORS * len(list(names)))
    return {name: MESSAGE_TYPE_COLORS.get(name) or next(other_colors) for name in names}

def nested_pie_colors(groups: list[int]) -> tuple[list, list]:
    """
    Colours for a pie inside another: groups has the number of inner wedges of each outer wedge.
    Each outer wedge and its inner wedges use shades of the same colour.
    """
    cmap = plt.colormaps["tab20c"]  # 5 colours with 4 shades each
    outer_colors = [cmap((4 * group) % 20) for group in range(len(groups))]
    inner_colors = [cmap((4 * group) % 20 + 1 + wedge % 3) for group, size in enumerate(groups) for wedge in range(size)]
    return outer_colors, inner_colors

def _norm_by_row(m):
    rows_shift_to_0 = (m - np.min(m, axis=1)[:, np.newaxis])
    rows_max_magnitude = np.ptp(m, axis=1)[:, np.newaxis]
    row_normalized_m = np.divide(rows_shift_to_0, rows_max_magnitude,
                                out=np.zeros(m.shape),
                                where=rows_max_magnitude!=0)
    return row_normalized_m

def plot_heatmat_mgs_offset(sar_by_svid_matrix, max_y_axis, y_ticks, y_label, title, txt, log_norm=False):

    sar_by_svid_matrix = list(sar_by_svid_matrix)
    if not any(sar_by_svid_matrix):
        print(f'Cant plot "{title}" because the message list is empty.')
        return

    total_messages = np.zeros((max_y_axis, 30))
    for i in np.arange(max_y_axis):
        tows_mod_60_sec = [tow % 60 for tow in sar_by_svid_matrix[i]]
        unique_tows, counts = np.unique(tows_mod_60_sec, return_counts=True)
        for tow, count in zip(unique_tows, counts):
            total_messages[i][tow//2] = count

    row_normalized_total_messages = _norm_by_row(total_messages)
    # A log scale needs at least two different values
    log_norm = log_norm and len(np.unique(row_normalized_total_messages[row_normalized_total_messages > 0])) > 1

    log_cmap = copy(plt.get_cmap('viridis'))
    log_cmap.set_bad(log_cmap(0))

    plt.figure(figsize=(9,6))
    plt.title(title)
    if log_norm:
        plt.pcolormesh(row_normalized_total_messages, cmap=log_cmap, edgecolors='k', linewidths=0.5, norm='log')
    else:
        plt.pcolormesh(row_normalized_total_messages, cmap=log_cmap, edgecolors='k', linewidths=0.5)
    plt.yticks(np.arange(max_y_axis) + 0.5, y_ticks, fontsize=12)
    plt.xticks(np.arange(30) + 0.5, [str(i) for i in np.arange(1,61,2)], fontsize=12)
    plt.ylabel(y_label, fontsize=12)
    plt.xlabel(f"Transmission time of the first page of the message (s)", fontsize=12)

    plt.colorbar()
    plt.figtext(0.5, 0.01, txt, wrap=True, horizontalalignment='center', fontsize=8)
    plt.tight_layout()


def plot_histogram_msg_offset(sar_by_svid_matrix, title):
    tows_mod_60_sec = []
    for svid in ALL_GAL_SATS:
        tows_mod_60_sec.extend([tow % 60 for tow in sar_by_svid_matrix[svid]])
    if not tows_mod_60_sec:
        print(f'Cant plot "{title}" because the message list is empty.')
        return
    plt.figure(figsize=(9,6))
    plt.title(title)
    plt.xlabel("Transmission time of the first page of the message (s)")
    plt.ylabel("Number of messages")
    unique_tows, counts = np.unique(tows_mod_60_sec, return_counts=True)
    str_unique_tows = [str(unique_tow) for unique_tow in unique_tows]
    plt.bar(str_unique_tows, counts)
    plt.tight_layout()
