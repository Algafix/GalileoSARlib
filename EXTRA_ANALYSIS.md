Extra analysis of the ENC25 data
========

Analysis of the unusual SAR messages in `ENC25_DATA/ENC25_sar_3_months.json`, done in December 2026. It explains the "strange" messages with a Beacon ID starting with `aaaaa`, the messages with the spare message code `0010`, and the content of the Test Service parameters.

Summary:

* **`aaaaa` messages are transmission errors**: a real message whose first page was replaced by a spare SAR page. Nothing is hidden in them.
* **Message code `0010` is a test campaign** on 2025/03/24-25 with four Dutch test beacons, short and long RLM, and counting patterns as parameters.
* **The Test Service parameters contain the time of the test session**: the hour of the week for the reference beacons, the day of the week for the `9c62fffffffff0X` beacons.

Data
---

* File: `ENC25_DATA/ENC25_sar_3_months.json` (Git LFS, `git lfs pull --include="ENC25_DATA/ENC25_sar_3_months.json"`), created with the older `extract_sar.py`, so the EWSS messages are saved as long RLM with message code `0101`.
* Period: 2025/01/16 00:00 to 2025/04/16 23:59 UTC, 25 satellites.
* The raw pages are in `ENC25_DATA/SBF/septDDD_inav.sbf` (DDD = day of the year).

| Messages | Number | Beacon IDs | Even parity |
| --- | ---: | ---: | --- |
| Test Service, Orbitography Protocol | 255150 | 23 | all OK |
| EWSS (long RLM, code `0101`) | 14639 | - | - |
| Ack Service, RLS Location Protocol | 6416 | 111 | all OK |
| Test Service, RLS Location Protocol | 1383 | 13 | all OK |
| Beacon ID `aaaaa...`, Test Service | 273 | 17 | 225 OK, 48 FAILED |
| Beacon ID `aaaaa...`, Ack Service | 10 | 9 | 3 OK, 7 FAILED |
| Short RLM, spare code `0010` | 68 | 2 | all OK |
| Long RLM, spare code `0010` | 44 | 2 | all OK |
| **Total** | **277983** | | |

The parity is not saved in this file, it was computed as the number of ones in Beacon ID + message code + parameters (it must be even, ICD section 5.3). The only messages with a wrong parity are the `aaaaa` ones.

Beacon ID `aaaaa...`: first page replaced by a spare page
---

### What they are

Each `aaaaa` Beacon ID is a real Beacon ID with its first 20 bits, which are the data of the first page of the message, replaced by `10101010101010101010` (`0xaaaaa`). The other 40 bits of the Beacon ID, the message code and the parameters are the ones of the real message.

| `aaaaa` Beacon ID | Real Beacon ID | Real beacon | Messages | Parity |
| --- | --- | --- | ---: | --- |
| `aaaaaa74630f1d0` | `9c621a74630f1d0` | TLS-EU1 | 56 | OK |
| `aaaaad2d630f0a0` | `9c027d2d630f0a0` | MSP-EU4 | 54 | OK |
| `aaaaa9ea630f100` | `998349ea630f100` | SMR-EU3 | 41 | OK |
| `aaaaaceb630f190` | `a0434ceb630f190` | SBG-EU2 | 28 | OK |
| `aaaaa9ae630f010` | `9a2299ae630f010` | LNC-EU5 | 27 | OK |
| `aaaaa8e6630f150` | `a96348e6630f150` | SON-EU6 | 23 | FAILED |
| `aaaaac3c630f1c0` | `d282ac3c630f1c0` | REU-EU7 | 19 | OK |
| `aaaaaa66630f0c0` | `cf63ea66630f0c0` | KLN-EU8 | 11 | FAILED |
| `aaaaaffffffff0X` (10 IDs) | `9c62fffffffff0X` | see below | 15 | FAILED |
| `aaaaa...fdff` (9 IDs, Ack Service) | `2ddb0...`, `21fa7...`, `2ddaa...`, `2c1aa...`, `1d1b2...`, `2ddb2...` | RLS Location Protocol | 10 | 3 OK, 7 FAILED |

The text that the old analysis decoded from these Beacon IDs is a consequence of this: "LS-EU1" is TLS-EU1 without its first character, and "?????E" is the `9c62fffffffff0X` family.

### Evidence

* **Unique match**: each of the 26 `aaaaa` Beacon IDs has the same last 40 bits as exactly one real Beacon ID.
* **Parity**: replacing 20 bits by `0xaaaaa` (10 ones) keeps the even parity only if the original 20 bits had an even number of ones. This predicts the parity of all 283 messages (26 of 26 Beacon IDs): for example the first 20 bits of TLS-EU1 are `9c621` (8 ones, parity OK) and the ones of SON-EU6 are `a9634` (9 ones, parity FAILED).
* **Same message on other satellites**: in 146 of the 283 cases another satellite transmitted the complete real message, with the same parameters, at the same second; in 70 more cases within 2 minutes.
* **Raw pages**: 2025/01/16 (`sept016_inav.sbf`), GST TOW 384923 (10:55:05 UTC), all pages with a correct CRC:

  ```text
  GST TOW   SVID 9 (complete)         SVID 13 (aaaaa message)
  384921    start=1 short aaaaa       start=1 short aaaaa      spare
  384923    start=1 short a0434       start=1 short aaaaa      <- first page
  384925    start=0 short ceb63       start=0 short ceb63
  384927    start=0 short 0f190       start=0 short 0f190
  384929    start=0 short f5203       start=0 short f5203
  384931    start=1 short aaaaa       start=1 short aaaaa      spare
  ```

  Satellite 13 transmitted a spare page instead of the first page of the message, the error is in the satellite or in the data uplinked to it, not in the receiver.

### Spare SAR data and the start bit rule

The OS SIS ICD v2.3 (section 4.3.8.2, Table 69) defines the spare SAR data as a start bit equal to 1 and 21 spare bits. The satellites transmit the spare bits as `0` (short RLM) and `10101010101010101010`.

The ICD also says that a page with the start bit equal to 1 contains service data only if the start bit of the next page is 0. So a receiver that follows the ICD takes the spare page as the first page of the message, and only the even parity can detect the error. Here it detected 55 of the 283 messages, because most of the reference beacons have an even number of ones in their first 20 bits.

### Occurrence

* About 0.1% of the short messages: 0.106% of the Test Service, 0.156% of the Ack Service.
* All 25 satellites, between 2 (SVID 02, of 12591 messages) and 24 (SVID 13, of 13235 messages).
* All months: 42 in January (from the 16th), 57 in February, 118 in March, 66 in April (until the 16th).
* By the GST second of the first page: 194 at second 23 (0.09% of the messages at that second) and 37 at second 3 (0.5%, five times more frequent).
* No pattern in the parameters or in the affected beacons: it looks like a random timing error when a message starts.

Spare message code `0010`: test campaign on 2025/03/24-25
---

The message code `0010` is spare for short RLM and "to be defined" for long RLM (OS SIS ICD v2.3, Table 108). All the messages come from four beacons that only appear with this code, all with country code 244 (Netherlands) and the RLS Location Protocol with beacon type Location Test Protocol:

| Time (UTC) | Beacon ID | RLM | Parameters (hex) | Messages |
| --- | --- | --- | --- | ---: |
| 2025/03/24 09:25-09:49 | `1e9b8562eabfdff` (TAC X043, serial 1493, no position) | short | `8000` | 18 |
| 2025/03/24 09:42-10:03 | `1e9b8582ea3fdff` (TAC X044, serial 1492, no position) | long | `000001111122222333334445` | 16 |
| 2025/03/24 10:48-11:29 | `1e9bb00003040dd` (TAC X384, serial 6) | short | `8001` | 23 |
| 2025/03/24 11:38-13:02 | `1e9bc00004050ee` (TAC X512, serial 8) | long | `555556666677777888889998` | 28 |
| 2025/03/25 09:10-10:52 | `1e9b8562eabfdff` | short | `fff1` | 27 |

* The long RLM parameters are counting patterns, `00000 1111 2222 3333 444` and `55555 6666 7777 8888 999`, where the last hexadecimal digit is changed by the parity bit. They are test vectors, not data.
* The last two Beacon IDs are also built by hand: `1e9b b 0000 3 04 0dd` and `1e9b c 0000 4 05 0ee`. Their position fields decode as N 8.0 E 110.5 and N 10.0 E 119.0, which is only a consequence of the pattern.
* The short RLM parameters `8000`/`8001` are a `1` followed by zeros (the last bit is the parity), the same as the Acknowledgement Type-1 (`10` and spare bits). `fff1` is twelve ones.
* Each message is repeated every 3 minutes (164-196 s) on several satellites, like the Acknowledgement Service.
* It is probably a test of the long RLM and of new Return Link Services, before they are defined in the ICD. This is an inference, the data does not say what is being tested.

On the same days there are also Test Service messages with the RLS Location Protocol from 12 Israeli test beacons (country code 428) with consecutive Beacon IDs (`359b9dc0fabfdff` ... `359b9dc10c3fdff`), between 2025/03/24 19:09 and 2025/03/25 17:12 UTC, 1381 messages, with the parameters all at zero (`0000` and `0001`, the last bit is the parity). They might be part of the same campaign.

Test Service parameters
---

The OS SIS ICD defines the parameters of the Test Service as reserved (Table 109), but the Galileo test messages have a structure:

| Bits | Content |
| --- | --- |
| 1-8 | Time of the test session, see below |
| 9-14 | Always `000000` |
| 15 | Always `1` |
| 16 | Parity bit |

All the satellites transmit the same parameters for the same message.

### Reference beacons: hour of the week

For the eight reference beacons of the Orbitography Protocol, bits 1-8 are the **hour of the week when the test session started, with Monday 00 UTC = 0** (0 to 167). It increases by 1 every hourly session and goes back to 0 every Monday, 13 times in the 13 weeks. The few sessions that do not match are the ones where the first messages were not received.

Each reference beacon has a test session every hour, with a message every 3 minutes for 27 minutes, starting at a fixed minute:

| Reference beacon | Beacon ID | Country | Session start | Messages |
| --- | --- | --- | --- | ---: |
| REU-EU7 | `d282ac3c630f1c0` | 660 France - Reunion | :01 | 14693 |
| SON-EU6 | `a96348e6630f150` | 331 Denmark - Greenland | :02 | 32879 |
| SMR-EU3 | `998349ea630f100` | 204 Portugal - Azores | :11 | 37910 |
| TLS-EU1 | `9c621a74630f1d0` | 227 France | :21 | 42313 |
| SBG-EU2 | `a0434ceb630f190` | 258 Norway | :31 | 33878 |
| KLN-EU8 | `cf63ea66630f0c0` | 635 France - Kerguelen | :32 | 5459 |
| MSP-EU4 | `9c027d2d630f0a0` | 224 Spain | :41 | 36428 |
| LNC-EU5 | `9a2299ae630f010` | 209 Cyprus | :51 | 37287 |

KLN-EU8 has fewer messages and its sessions start later in the hour (:32, :35, :38...) or are missing, probably because of the visibility of the beacon.

### `9c62fffffffff0X` beacons: day of the week

These 15 Beacon IDs (shown as "V?????E" by the Orbitography Protocol parser) are country code 227 (France), user protocol `000` (Orbitography), all the identification bits to 1, and a last hexadecimal digit that identifies a daily session at a fixed UTC hour, always the same in the 3 months:

| Last digit | Session (UTC) | Messages | | Last digit | Session (UTC) | Messages |
| --- | --- | ---: | --- | --- | --- | ---: |
| `0` | 01h (only until 2025/02/14) | 10 | | `8` | 13h | 911 |
| `1` | 02h | 671 | | `f` | 14h | 889 |
| `2` | 04h | 1113 | | `a` | 16h | 1790 |
| `3` | 05h | 1660 | | `9` | 17h | 706 |
| `4` | 07h | 450 | | `c` | 19h | 1169 |
| `5` | 08h | 1335 | | `6` | 22h | 1358 |
| `e` | 10h | 1629 | | `d` | 23h (from 2025/01/22) | 107 |
| `7` | 11h | 505 | | `b` | not seen | 0 |

The sessions start at hh:01 and have a message every 3 minutes for 27 minutes. Bits 1-8 of the parameters are the **day of the week, with Monday = 0** (0 to 6), it matches all the 14303 messages. They are probably additional test sessions of the French SAR ground segment (Toulouse), one Beacon ID per session.

Related: message code `0011` on 2026/12/15
---

Not in the ENC25 data, it is in the recording of 2026/12/15 (`sept349_inav.sbf`, 06:00-17:59 UTC): 166 short RLM with the spare message code `0011`, all with a correct parity, all to the Beacon ID `9c77fff01a4f000`. It is a second generation beacon (C/S T.018 15 Hex ID): France, TAC 65532 (65521-65535 are reserved for system beacons), serial 420, test protocol flag 1, vessel ID type `111` "Reserved for System Testing". Six parameter values were transmitted between 14:15 and 16:27 UTC, 19 or 32 times each:

| Parameters | Messages | Time (UTC) |
| --- | ---: | --- |
| `1100000000000000` | 19 | 14:15-14:42 |
| `1000000010000000` | 32 | 14:55-16:20 |
| `1000000110000001` | 32 | 15:05-16:20 |
| `1000000100000000` | 32 | 15:25-16:20 |
| `1000000100000011` | 32 | 15:34-16:20 |
| `0001000110000001` | 19 | 16:00-16:27 |

C/S T.018 Rev. 14 defines the RLS Type 3 Two-Way Communication (TWC), whose Galileo message is "defined in the Galileo OS SIS ICD Issue TBD", with a "Pilot Phase". The `0011` messages are probably a test of this service, but the format is not published.

How the analysis was done
---

The 3-month file was reduced to one line per message, and the rest of the analysis was done on that table:

```python
import csv, json
messages = json.load(open('ENC25_DATA/ENC25_sar_3_months.json'))
with open('all.tsv', 'w') as fd:
    out = csv.writer(fd, delimiter='\t')
    for m in messages:
        md = m['metadata']
        out.writerow([md['utc'], md['wn'], md['tow'], md['svid'], m['rlm_id']['value'], m['beacon_id']['raw_value'],
                      m['message_code']['raw_value'], m['message_code']['value'], m['rlm_params']['raw_value'],
                      (m.get('beacon_id_parsing_subblock') or {}).get('protocol_code', {}).get('value', '')])
```

* Parity: `(bin(int(beacon_id, 16)).count('1') + message_code.count('1') + parameters.count('1')) % 2 == 0`.
* `aaaaa` matching: index the other messages by `beacon_id[5:]` and look up `aaaaa_id[5:]`.
* Raw pages: the SBF files can be read from the local Git LFS cache without checking them out, at `.git/lfs/objects/<oid[0:2]>/<oid[2:4]>/<oid>`, where `oid` is in the pointer file (`git show HEAD:ENC25_DATA/SBF/sept016_inav.sbf`). `input_modules.input_sbf.SBF` gives the pages with `start_bit`, `rlm_id` and `rlm_data`.
* Test parameters: group the messages of each Beacon ID in sessions (same parameters, consecutive messages every 3 minutes) and compare bits 1-8 with `weekday * 24 + hour` (or `weekday`) of the first message of the session, in UTC.
