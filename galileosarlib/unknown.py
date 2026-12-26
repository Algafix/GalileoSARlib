"""
Selection of the messages that are not completely understood, to look at them later.
To be populated with new checks as they are discovered.
"""
from galileosarlib.sar_ewss_enums import MESSAGE_CODES
from galileosarlib.templates import BASE_BEACON_ID

# First page of the message replaced by a spare one, see EXTRA_ANALYSIS.md
SPARE_PAGE_BEACON_PREFIX = 'aaaaa'


def unknown_reasons(message: dict) -> list[str]:
    """Why the message could not be decoded correctly. Empty if there is nothing strange in it."""
    if message['message_code']['value'] == MESSAGE_CODES.EWSS.name:
        return [] if 'camf_subblock' in message else ['EWSS format unknown']

    reasons = []
    if message['parity']['value'] != 'OK':
        reasons.append('Wrong parity')
    if message['message_code']['value'] == MESSAGE_CODES.SPARE.name:
        reasons.append('Spare message code')

    if message['beacon_id']['raw_value'].startswith(SPARE_PAGE_BEACON_PREFIX):
        # The rest of the Beacon ID has no meaning
        reasons.append('First page replaced by a spare page')
        return reasons

    beacon = message['beacon_id_parsing_subblock']
    if beacon['protocol_code']['value'] == 'Unknown':
        reasons.append('Beacon ID protocol unknown')
    elif beacon.keys() == BASE_BEACON_ID.keys():
        reasons.append('Beacon ID protocol not decoded')
    return reasons
