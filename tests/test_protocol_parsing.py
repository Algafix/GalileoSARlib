import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from bitstring import BitArray

from auxiliary.mod_baudot_code import MOD_BAUDOT_CODE
from auxiliary.protocol_parsing import parse_beacon_id

BAUDOT = {char: bits for bits, char in MOD_BAUDOT_CODE.items()}


def parse_hex_id(hex_id: str) -> dict:
    return parse_beacon_id(BitArray(hex=hex_id))


class SecondGenerationBeaconTest(unittest.TestCase):

    def test_t018_appendix_b_example(self):
        # C/S T.018 Appendix B.2: country 201, TAC 230, serial 573, no test, no vessel ID
        parsed = parse_hex_id('9934039823D0000')
        self.assertEqual(parsed['protocol_code']['value'], 'Second Generation Beacon')
        self.assertEqual(parsed['protocol_code']['raw_value'], '101')
        self.assertEqual(parsed['country_code']['raw_value'], 201)
        self.assertEqual(parsed['tac']['value'], 230)
        self.assertEqual(parsed['serial_num']['value'], 573)
        self.assertEqual(parsed['test_protocol']['value'], 'Normal operation')
        self.assertEqual(parsed['vessel_id_type']['raw_value'], '000')
        self.assertEqual(parsed['vessel_id_start']['raw_value'], '0' * 12)

    def test_system_test_beacon(self):
        # Beacon that received the 0011 short RLMs on 2026/12/15
        parsed = parse_hex_id('9c77fff01a4f000')
        self.assertEqual(parsed['country_code']['value'], 'France')
        self.assertEqual(parsed['tac']['value'], '65532 (System beacon)')
        self.assertEqual(parsed['tac']['raw_value'], f"{65532:016b}")
        self.assertEqual(parsed['serial_num']['value'], 420)
        self.assertEqual(parsed['test_protocol']['value'], 'Test')
        self.assertEqual(parsed['vessel_id_type']['value'], 'Reserved for System Testing')
        self.assertEqual(parsed['tac_subblock']['manufacturer']['value'], 'unknown')

    def test_calibration_beacons(self):
        # SGB IDs of the CALBEs in the Galileo SAR SDD v3.0, Table 4
        for hex_id, country, serial in (('A057FFFF4CCF000', 258, 13516),
                                        ('9C17FFFE7D0F000', 224, 10192),
                                        ('9A37FFFE998F000', 209, 10648)):
            with self.subTest(hex_id=hex_id):
                parsed = parse_hex_id(hex_id)
                self.assertEqual(parsed['country_code']['raw_value'], country)
                self.assertEqual(parsed['tac']['value'], '65535 (System beacon)')
                self.assertEqual(parsed['serial_num']['value'], serial)


class ParentShipMMSITest(unittest.TestCase):
    """MMSI 98MIDXXXX: 98M in the country code, IDXXXX in the beacon ID (C/S T.001 A1.2.3)"""

    def test_rls_location_protocol(self):
        bits = ('0' + f"{982:010b}" + '1101' + '01' + '1111' + f"{247123:020b}"
                + '011111111' + '0111111111')
        parsed = parse_beacon_id(BitArray(bin=bits))
        self.assertEqual(parsed['protocol_code']['value'], 'RLS Location Protocol')
        self.assertEqual(parsed['country_code']['value'], 'Craft associated with a parent ship (98M)')
        self.assertEqual(parsed['truncated_mmsi']['value'], '247123')
        self.assertEqual(parsed['registration_country']['value'], 'Spain')
        self.assertEqual(parsed['registration_country']['raw_value'], 'MMSI 982247123')

    def test_epirb_maritime_user_protocol(self):
        bits = ('1' + f"{982:010b}" + '010' + ''.join(BAUDOT[c] for c in '471234')
                + BAUDOT['0'] + '00' + '01')
        parsed = parse_beacon_id(BitArray(bin=bits))
        self.assertEqual(parsed['protocol_code']['value'], 'EPIRB - Maritime User Protocol')
        self.assertEqual(parsed['registration_country']['value'], 'Italy')
        self.assertEqual(parsed['registration_country']['raw_value'], 'MMSI 982471234')

    def test_normal_mmsi_has_no_registration_country(self):
        bits = ('0' + f"{224:010b}" + '1101' + '01' + '1111' + f"{123456:020b}"
                + '011111111' + '0111111111')
        parsed = parse_beacon_id(BitArray(bin=bits))
        self.assertEqual(parsed['country_code']['value'], 'Spain')
        self.assertNotIn('registration_country', parsed)


if __name__ == '__main__':
    unittest.main()
