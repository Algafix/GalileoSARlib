"""
Decoding of the Emergency Warning Satellite Service (EWSS) messages.

The 122 bits of the Common Alert Message Format (CAMF) follow the EWSS CAMF specification v1.2.
Their position inside the 160 bits message follows what the satellites transmitted on 2026/12/01,
which is not what the Galileo OS SIS ICD v2.3 specifies:

    bits (from 1)     transmitted on 2026/12/01     ICD v2.3
    CAMF              1-56, 65-130                  5-60, 65-120, 141-150
    message code      61-64                         61-64
    zeros             57-60, 131-159                1-4, 151-160
    check             parity in bit 160             LRC in bits 121-140
"""
import math
from datetime import datetime, timedelta

from bitstring import BitArray

from galileosarlib.camf_tables import (EWMEnum, MessageType, CountryRegion, Hazard, Severity, HazardDuration, LibrarySelection,
                               InternationalLibraryA, InternationalLibraryB, InternationalLibraryC,
                               SpecificSettings, HAZARD_DETAILS)

MESSAGE_BITS = 160
FORMAT_NAME = 'Transmitted on 2026/12/01'
CAMF_SLICES = (slice(0, 56), slice(64, 130))
ZERO_SLICES = (slice(56, 60), slice(130, 159))

CAMF_FIELDS = (
    ('type', 2), ('country', 9), ('provider', 5),
    ('hazard', 7), ('severity', 2),
    ('onset_week', 1), ('onset_tow', 14), ('duration', 2),
    ('library', 1), ('library_version', 3), ('instruction_a', 5), ('instruction_b', 5),
    ('lat', 16), ('lon', 17), ('semi_major', 5), ('semi_minor', 5), ('azimuth', 6),
    ('settings_type', 2), ('settings', 15),
)

MINUTES_PER_WEEK = 7 * 24 * 60

EARTH_RADIUS_KM = 6378.137
LAT_STEP = 180 / (2**16 - 1)
LON_STEP = 360 / (2**17 - 1)
MIN_AXIS_KM = EARTH_RADIUS_KM * math.radians(LAT_STEP) / math.sqrt(2)
MAX_AXIS_KM = 2500


def split_bits(bits: BitArray, fields) -> dict[str, BitArray]:
    """
    Cuts the bits in consecutive fields, given as (name, length).
    Returns a dict with the field name as key and the corresponding bits as value.
    """
    split = {}
    start = 0
    for name, length in fields:
        split[name] = bits[start:start+length]
        start += length
    return split

def field(name: str, value, *raw_bits: BitArray) -> dict:
    """The enum members are saved as their label, json would save them as their code."""
    if isinstance(value, EWMEnum):
        value = str(value)
    return {'name': name, 'value': value, 'raw_value': ' '.join(bits.bin for bits in raw_bits)}

def axis_length(code: int) -> float:
    return MIN_AXIS_KM * (MAX_AXIS_KM / MIN_AXIS_KM) ** (code / 31)

def refined_axis_length(code: int, refinement: int) -> float:
    previous_length = axis_length(code - 1) if code > 0 else 0
    return axis_length(code) - refinement / 8 * (axis_length(code) - previous_length)

def hazard_centre_offset(code: int) -> float:
    return -10 + (code if code <= 63 else code + 1) * 20 / 2**7

def wrap_lon(lon: float) -> float:
    return (lon + 180) % 360 - 180

def move_position(lat: float, lon: float, distance_km: float, angle_from_east: float):
    """The CAMF does not define how to project the distance, a spherical Earth is used."""
    lat_rad = math.radians(lat)
    angle = math.radians(angle_from_east)
    distance = distance_km / EARTH_RADIUS_KM
    sin_lat = math.sin(lat_rad) * math.cos(distance) + math.cos(lat_rad) * math.sin(distance) * math.sin(angle)
    new_lat = math.asin(max(-1, min(1, sin_lat)))
    delta_lon = math.atan2(math.cos(angle) * math.sin(distance) * math.cos(lat_rad),
                           math.cos(distance) - math.sin(lat_rad) * math.sin(new_lat))
    return math.degrees(new_lat), wrap_lon(lon + math.degrees(delta_lon))


def parse_onset(week: BitArray, tow: BitArray, reception_time: datetime) -> str:
    """
    The onset is relative to the week when the message is received. The CAMF week starts on
    Monday 00:00 UTC, while the Galileo week starts on Sunday.
    """
    if tow.uint == 0:
        return 'Not used'
    if tow.uint > MINUTES_PER_WEEK:
        return 'Reserved'
    monday = datetime(reception_time.year, reception_time.month, reception_time.day) - timedelta(days=reception_time.weekday())
    onset = monday + timedelta(weeks=week.uint, minutes=tow.uint - 1)
    return onset.strftime('%Y/%m/%d %H:%M')

def parse_instruction(code: BitArray, library: LibrarySelection, international_library) -> EWMEnum | str:
    if library == LibrarySelection.INTERNATIONAL:
        return international_library(code.bin)
    return 'Defined by the country/region library'

def parse_refined_ellipse(settings: BitArray, camf: dict) -> dict:
    bits = split_bits(settings, (('lat', 3), ('lon', 3), ('semi_major', 3), ('semi_minor', 3)))
    lat = -90 + (camf['lat'].uint + bits['lat'].uint / 8) * LAT_STEP
    lon = -180 + (camf['lon'].uint + bits['lon'].uint / 8) * LON_STEP
    semi_major = refined_axis_length(camf['semi_major'].uint, bits['semi_major'].uint)
    semi_minor = refined_axis_length(camf['semi_minor'].uint, bits['semi_minor'].uint)
    return {
        'refined_lat': field('Refined centre latitude [deg]', round(lat, 6), bits['lat']),
        'refined_lon': field('Refined centre longitude [deg]', round(lon, 6), bits['lon']),
        'refined_semi_major': field('Refined semi-major axis [km]', round(semi_major, 3), bits['semi_major']),
        'refined_semi_minor': field('Refined semi-minor axis [km]', round(semi_minor, 3), bits['semi_minor']),
    }

def parse_hazard_centre(settings: BitArray, camf: dict) -> dict:
    bits = split_bits(settings, (('lat', 7), ('lon', 7)))
    lat = -90 + camf['lat'].uint * LAT_STEP + hazard_centre_offset(bits['lat'].uint)
    lon = -180 + camf['lon'].uint * LON_STEP + hazard_centre_offset(bits['lon'].uint)
    return {
        'hazard_lat': field('Hazard centre latitude [deg]', round(lat, 6), bits['lat']),
        'hazard_lon': field('Hazard centre longitude [deg]', round(wrap_lon(lon), 6), bits['lon']),
    }

def parse_secondary_ellipse(settings: BitArray, camf: dict) -> dict:
    bits = split_bits(settings, (('shift', 2), ('factor', 3), ('bearing', 5), ('instruction', 5)))
    main_lat = -90 + camf['lat'].uint * LAT_STEP
    main_lon = -180 + camf['lon'].uint * LON_STEP
    semi_major = axis_length(camf['semi_major'].uint)
    semi_minor = axis_length(camf['semi_minor'].uint)
    factor = (bits['factor'].uint + 1) / 4
    azimuth = -90 + camf['azimuth'].uint * 180 / 2**6 + bits['bearing'].uint * 360 / 2**5
    lat, lon = move_position(main_lat, main_lon, bits['shift'].uint * semi_major, azimuth)
    return {
        'secondary_lat': field('Secondary ellipse centre latitude [deg]', round(lat, 6), bits['shift'], bits['bearing']),
        'secondary_lon': field('Secondary ellipse centre longitude [deg]', round(lon, 6), bits['shift'], bits['bearing']),
        'secondary_semi_major': field('Secondary ellipse semi-major axis [km]', round(semi_major * factor, 3), bits['factor']),
        'secondary_semi_minor': field('Secondary ellipse semi-minor axis [km]', round(semi_minor * factor, 3), bits['factor']),
        # An ellipse is the same after half a turn
        'secondary_azimuth': field('Secondary ellipse azimuth from East to North [deg]', (azimuth + 90) % 180 - 90, bits['bearing']),
        'secondary_instruction': field('Secondary ellipse instruction', InternationalLibraryC(bits['instruction'].bin), bits['instruction']),
    }

def parse_hazard_details(settings: BitArray, camf: dict) -> dict:
    details = HAZARD_DETAILS.get(Hazard(camf['hazard'].bin), ())
    details_dict = {}
    start = 0
    for key, name, length, values in details:
        code = settings[start:start+length]
        value = values[code.uint] if code.uint < len(values) else 'Reserved'
        details_dict[key] = field(name, value, code)
        start += length
    return details_dict

SETTINGS_PARSERS = {
    SpecificSettings.REFINED_ELLIPSE: parse_refined_ellipse,
    SpecificSettings.HAZARD_CENTRE: parse_hazard_centre,
    SpecificSettings.SECONDARY_ELLIPSE: parse_secondary_ellipse,
    SpecificSettings.HAZARD_DETAILS: parse_hazard_details,
}

def parse_camf(camf_bits: BitArray, reception_time: datetime) -> dict:

    camf = split_bits(camf_bits, CAMF_FIELDS)
    library = LibrarySelection(camf['library'].bin)
    settings_type = SpecificSettings(camf['settings_type'].bin)
    alert_id = camf['country'] + camf['provider'] + camf['hazard'] + camf['onset_week'] + camf['onset_tow']

    return {
        'alert_id': {'name': 'Alert ID', 'raw_value': alert_id.hex},
        'type': field('Message Type', MessageType(camf['type'].bin), camf['type']),
        'country': field('Country/Region', CountryRegion(camf['country'].bin), camf['country']),
        'provider': field('Provider', f"Provider {camf['provider'].uint + 1}", camf['provider']),
        'hazard': field('Hazard', Hazard(camf['hazard'].bin), camf['hazard']),
        'severity': field('Severity', Severity(camf['severity'].bin), camf['severity']),
        'onset': field('Hazard Onset (UTC)', parse_onset(camf['onset_week'], camf['onset_tow'], reception_time),
                       camf['onset_week'], camf['onset_tow']),
        'duration': field('Hazard Duration', HazardDuration(camf['duration'].bin), camf['duration']),
        'library': field('Instruction Library', library, camf['library']),
        'library_version': field('Library Version', camf['library_version'].uint + 1, camf['library_version']),
        'instruction_a': field('Instruction A', parse_instruction(camf['instruction_a'], library, InternationalLibraryA), camf['instruction_a']),
        'instruction_b': field('Instruction B', parse_instruction(camf['instruction_b'], library, InternationalLibraryB), camf['instruction_b']),
        'lat': field('Centre latitude [deg]', round(-90 + camf['lat'].uint * LAT_STEP, 6), camf['lat']),
        'lon': field('Centre longitude [deg]', round(-180 + camf['lon'].uint * LON_STEP, 6), camf['lon']),
        'semi_major': field('Semi-major axis [km]', round(axis_length(camf['semi_major'].uint), 3), camf['semi_major']),
        'semi_minor': field('Semi-minor axis [km]', round(axis_length(camf['semi_minor'].uint), 3), camf['semi_minor']),
        'azimuth': field('Azimuth from East to North [deg]', -90 + camf['azimuth'].uint * 180 / 2**6, camf['azimuth']),
        'settings_type': field('Specific Settings', settings_type, camf['settings_type'], camf['settings']),
        'settings_subblock': SETTINGS_PARSERS[settings_type](camf['settings'], camf),
    }

def is_known_format(message: BitArray) -> bool:
    if len(message) != MESSAGE_BITS:
        return False
    return message.count(True) % 2 == 0 and not any(message[zeros].any(True) for zeros in ZERO_SLICES)

def parse_ewss_message(message: BitArray, reception_time: datetime) -> dict:
    """
    The official format is not what we have seen in the wild. To be adapted in the future.
    :param message: The bits of the message, including the message code. Only the 160 bits ones can have a known format.
    :param reception_time: UTC time of the first page of the message.
    :return: Dict with the format and, only if the format is known, the decoded CAMF.
    """
    if not is_known_format(message):
        return {'format': {'name': 'Format', 'value': 'Unknown'}}

    camf_bits = BitArray().join(message[camf_slice] for camf_slice in CAMF_SLICES)
    return {
        'format': {'name': 'Format', 'value': FORMAT_NAME},
        'camf_subblock': parse_camf(camf_bits, reception_time),
    }
