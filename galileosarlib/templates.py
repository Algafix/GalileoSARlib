
def print_sar_message(sar_message: dict, tab='\t'):
    for key, block in sar_message.items():
        if key == 'metadata':
            print(f"{block['utc']} - {block['wn']} {block['tow']} - SVID {block['svid']}")
        else:
            try:
                if 'subblock' in key:
                    print_sar_message(block, tab+'\t')
                elif 'value' in block and 'raw_value' in block:
                    print(f"{tab}{block['name']}: {block['value']} ({block['raw_value']})")
                elif 'raw_value' in block:
                    print(f"{tab}{block['name']}: {block['raw_value']}")
                elif 'value' in block:
                    print(f"{tab}{block['name']}: {block['value']}")
            except Exception:
                print(f"{tab}{key}: None")

BASE_SAR_MESSAGE = {
    'metadata' : {},
    'rlm_id': {
        'name': 'RLM Identifier',
    },
    'beacon_id': {
        'name': 'Beacon ID',
    },
    'message_code': {
        'name': 'Message Code',
    },
    'rlm_params': {
        'name': 'SRL Parameters',
    },
    'parity': {
        'name': 'Parity',
    },
    'beacon_id_parsing_subblock': None,
}

BASE_EWSS_MESSAGE = {
    'metadata' : {},
    'message_code': {
        'name': 'Message Code',
    },
    'ewss_data': {
        'name': 'EWSS Data',
    },
}

BASE_BEACON_ID = {
    'protocol_flag': {
        'name': 'Protocol Type',
    },
    'country_code': {
        'name': 'Country Code',
    },
    'protocol_code': {
        'name': 'Protocol Code',
    },
}

RLS_LOCATION_PROTOCOL = {
    'beacon_type': {
        'name': 'Beacon Type',
    },
    'trunc_tac': {
        'name': 'C/S RLS TAC (trunc)',
    },
    'tac': {
        'name': 'C/S RLS TAC',
    },
    'tac_subblock': {
        'manufacturer': {
            'name': 'Manufacturer',
        },
        'model_name': {
            'name': 'Model',
        },
        'last_rev_date': {
            'name': 'Last rev. Date',
        },
        'navigation': {
            'name': 'Nav Info',
        },
    },
    'serial_num': {
        'name': 'Serial Number',
    },
    'truncated_mmsi': {
        'name': '6-digit MMSI',
    },
    'lat': {
        'name': 'Lat',
    },
    'lon': {
        'name': 'Lon',
    },
}

SGB_PROTOCOL = {
    'tac': {
        'name': 'C/S TAC',
    },
    'tac_subblock': {
        'manufacturer': {
            'name': 'Manufacturer',
        },
        'model_name': {
            'name': 'Model',
        },
        'last_rev_date': {
            'name': 'Last rev. Date',
        },
        'navigation': {
            'name': 'Nav Info',
        },
    },
    'serial_num': {
        'name': 'Serial Number',
    },
    'test_protocol': {
        'name': 'Test Protocol Flag',
    },
    'vessel_id_type': {
        'name': 'Aircraft/Vessel ID Type',
    },
    'vessel_id_start': {
        'name': 'Aircraft/Vessel ID (first 12 bits)',
    },
}

ORBITOGRAPHY_PROTOCOL = {
    'beacon_id_text': {
        'name': 'Orbitography Beacon ID',
    },
    'trail_bits': {
        'name': 'Four Zeros',
    }
}

EPIRB_MARITIME_USER_PROTOCOL = {
    'truncated_mmsi': {
        'name': '6-digit MMSI',
    },
    'specific_beacon_number': {
        'name': 'Specific Beacon Number',
    },
    'spare': {
        'name': 'Spare',
    },
    'auxiliary_device_type': {
        'name': 'Auxiliary Radio-Location Device Type(s)',
    },
}

