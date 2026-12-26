GalileoSARlib
========

GalileoSARlib is an open-source Python library that can be used for research purposes on the Search and Rescue return link provided by Galileo in the E1-B signal.

The Galileo E1-B Return Link contemplates 2 types of service:

* Short-RLM: `Acknowledgment Service Type-1`
* Short-RLM: `Test Service`

Then, the Beacon-ID for each of these services contains partial data of a Cospas-Sarsat protocol. Currently, the following are supported:

* Orbitography Protocol -> Transmitted in the `Test Service`
* RLS Location Protocol -> Transmitted in the `Acknowledgment Service Type-1` and `Test Service`
* EPIRB - Maritime User Protocol
* Second Generation Beacon 15 Hex ID (C/S T.018) -> Seen on 2026/12/15 with the spare message code `0011`, sent to a system test beacon. Probably a trial of the RLS Type-3 Two-Way Communication service, whose message format is not published yet.

If more protocols are seen in the future, we will implement them.

Currently, we only support SBF files as input, but this will be extended.
The parsed output of the library is displayed to console and saved into json files.

The library also extracts the Emergency Warning Satellite Service (EWSS) messages, which are transmitted in the same field of the E1-B signal.

Documentation
---

You may be interested in the presentation given at the European Conference of Navigation 2025 on the analysis of 90 days of the Galileo Return Link Service.

* Paper: [local](ENC25_DATA/ENC25_SAR_paper.pdf) - [online](https://www.mdpi.com/2673-4591/126/1/13)
* Slides: [local](ENC25_DATA/ENC25_SAR_presentation.pdf)

Installation
---

Python 3.11 or newer is required. From the root of the repository, preferably in a virtual environment:

```[shell]
pip install .              # the library and the galileosar command
```

After installing, `galileosar` and `python3 extract_sar_ewss.py` are the same program.

Usage
---

```[shell]
usage: extract_sar_ewss.py [-h] [-u] [-t] [-e | -s] [in_file] [out_file]

Parse the Galileo I/NAV message for E1-B to extract the SAR return link
messages and the EWSS messages.

positional arguments:
  in_file
  out_file         base name of the output files <out_file>_sar.json and
                   <out_file>_ewss.json (default: in_file without its
                   extension)

options:
  -h, --help       show this help message and exit
  -u, --unknown    create also the file <out_file>_unknown.json with the
                   messages that could not be decoded correctly

console options:
  what is printed, the files always have all the messages

  -t, --skip-test  don't print the SAR Test Service messages
  -e, --ewss-only  print only the EWSS messages
  -s, --sar-only   print only the SAR return link messages
```

The SAR and EWSS messages are extracted in a single run and always saved in two different files, one for each type. The console options only change what is printed. The EWSS file contains the raw bits of each message and its decoded content.

With `-u`, the messages that could not be decoded correctly are also copied to `<out_file>_unknown.json`, with the reasons in `unknown_reasons`: wrong parity, spare message code, first page replaced by a spare page (see [EXTRA_ANALYSIS.md](EXTRA_ANALYSIS.md)), Beacon ID protocol unknown or not decoded, and EWSS format unknown. The checks are in [unknown.py](galileosarlib/unknown.py).

The content of the EWSS messages follows the Common Alert Message Format ([CAMF v1.2](documentation/EWSS-CAMF_v1.2.pdf)). Its position in the message is the one transmitted on 2026/12/01, which is different from the [OS SIS ICD v2.3](documentation/Galileo_OS_SIS_ICD_v2.3.pdf). Messages with any other format are saved without decoding, with the format `Unknown`.

To run the tests:

```[shell]
python3 -m unittest discover -s tests
```

Example console output of an EWSS message:

```[shell]
2026/12/01 11:10:15 - 2447 213033 - SVID 05
        Message Code: EWSS (0101)
        EWSS Data: 4d848e8835808c05bf27865c1ccf026000000000
        Format: Transmitted on 2026/12/01
                Alert ID: 361238835
                Message Type: Alert (01)
                Country/Region: Italy (001101100)
                Provider: Provider 5 (00100)
                Hazard: MET - Heat wave (1000111)
                Severity: Moderate - possible threat to life or property (01)
                Hazard Onset (UTC): 2026/12/01 11:00 (0 00100000110101)
                Hazard Duration: between 6 and 12 hours (10)
                Instruction Library: International library (0)
                Library Version: 1 (000)
                Instruction A: Seek out a cellar or interior rooms on lower floors. (00100)
                Instruction B: Moderate intensity weather phenomena expected. BE AWARE, keep up to date with the latest weather forecast. Moderate damages to people and properties may occur, especially to those vulnerable or in exposed areas. (01100)
                Centre latitude [deg]: 44.406043 (1011111100100111)
                Centre longitude [deg]: 8.944313 (10000110010111000)
                Semi-major axis [km]: 1.788 (00111)
                Semi-minor axis [km]: 1.322 (00110)
                Azimuth from East to North [deg]: -5.625 (011110)
                Specific Settings: Improved resolution of main ellipse (00 000100110000000)
                        Refined centre latitude [deg]: 44.406043 (000)
                        Refined centre longitude [deg]: 8.945686 (100)
                        Refined semi-major axis [km]: 1.439 (110)
                        Refined semi-minor axis [km]: 1.322 (000)
```

Example console output of SAR messages:

```[shell]
2024/05/08 01:03:55 - 2313 263053 - SVID 09
        RLM Identifier: SHORT_RLM (0)
        Beacon ID: 2ddb2de67f3fdff
        Message Code: ACK_SERVICE (0001)
        SRL Parameters: 1000000000000001
        Parity: OK (1)
                Protocol Type: Standard or national location protocols (0)
                Country Code: United States of America (366)
                Protocol Code: RLS Location Protocol (1101)
                Beacon Type: PLB (10)
                C/S RLS TAC (trunc): 367 (0101101111)
                C/S RLS TAC: 3367
                        Manufacturer: Ocean Signal Ltd.
                        Model: PLB-450
                        Last rev. Date: 2023-06-23
                        Nav Info: Int
                Serial Number: 3326 (00110011111110)
                Lat: No position (0 11111111)
                Lon: No position (0 111111111)

2024/05/29 14:20:55 - 2316 310873 - SVID 09
        RLM Identifier: SHORT_RLM (0)
        Beacon ID: 21fa783aa23fdff
        Message Code: ACK_SERVICE (0001)
        SRL Parameters: 1000000000000000
        Parity: OK (0)
                Protocol Type: Standard or national location protocols (0)
                Country Code: Republic of Türkiye (271)
                Protocol Code: RLS Location Protocol (1101)
                Beacon Type: First EPIRB on Vessel (00)
                6-digit MMSI: 30020 (00000111010101000100)
                Lat: No position (0 11111111)
                Lon: No position (0 111111111)

2024/05/29 12:06:11 - 2316 302789 - SVID 10
        RLM Identifier: SHORT_RLM (0)
        Beacon ID: 9a22be29630f010
        Message Code: TEST_SERVICE (1111)
        SRL Parameters: 0011101100000010
        Parity: OK (0)
                Protocol Type: User or user-location protocols (1)
                Country Code: Cyprus (Republic of) (209)
                Protocol Code: Orbitography Protocol (000)
                Orbitography Beacon ID: GAL-EU5 (101011111000101001011000110000111100000001)
                Four Zeros: 0000
```

Plotting
---

The scripts in `plotting/` take the output of `extract_sar_ewss.py` as argument, either one of the two files or the name without the `_sar.json`/`_ewss.json` ending, and load both the SAR and the EWSS messages. The older files with SAR and EWSS messages together (`raw_data/`, `ENC25_DATA/`) can also be used.

```[shell]
python3 plotting/sar_messages_stats.py sept335_inav
python3 plotting/offset_analysis.py raw_data/sept100.json
```

* `offset_analysis.py`: transmission time of the messages in the SAR/EWSS field, for all the messages and by type of message.
* `sar_messages_stats.py`: usage of the SAR/EWSS field by RLM type and service, and protocols of the SAR messages.
* `orbitography_analysis.py`: Orbitography Protocol messages by satellite and reference beacon.
* `rls_loc_prot_analysis.py`: RLS Location Protocol messages by beacon type and registration country.
* `strange_message_analysis.py`: prints the test messages with a Beacon ID starting with `AAAAA`.
* `undefined_rls_analysis.py`: summary of the SAR messages in the `<name>_unknown.json` file created with `extract_sar_ewss.py -u`, or in an older `<name>_unknown_protocols.json`.
