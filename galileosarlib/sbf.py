import socket
import signal
import binascii
from dataclasses import dataclass

from bitstring import BitArray

from galileosarlib.gst import GST
from galileosarlib.sar_ewss_enums import RLM


SYNC = b'$@'
SBF_HEADER_BYTES = 8
GAL_RAW_INAV = 4023
GAL_L1BC = 17

TOW_DNU = 4294967295
WNc_DNU = 65535

NAV_REAL_SIZE = 234


@dataclass(frozen=True, slots=True)
class SarPage:
    svid: int
    gst: GST
    start_bit: bool
    rlm_id: RLM
    rlm_data: BitArray      # 20 bits


def parse_inav(block: bytes) -> SarPage | None:

    block_num = int.from_bytes(block[4:6], "little") & 0x1FFF
    if block_num != GAL_RAW_INAV:  # and revision?
        return None

    tow = int.from_bytes(block[8:12], 'little')
    wn_c = int.from_bytes(block[12:14], 'little')
    svid = block[14] - 70
    crc_passed = block[15]
    signal = block[17] & 0x1F

    if not crc_passed or signal != GAL_L1BC or tow == TOW_DNU or wn_c == WNc_DNU or not 1<= svid <= 36:
        return None

    nav_bits_raw = block[20:20 + 4 * 8]  # 4 bytes * 8 blocks of 4 bytes each
    nav_bits = BitArray(hex="".join([nav_bits_raw[i:i + 4][::-1].hex() for i in range(0, len(nav_bits_raw), 4)])[:NAV_REAL_SIZE])
    nav_bits.insert('0b000000', 114)

    if nav_bits[1] or nav_bits[2:8].uint == 63:  # alert or dummy page
        return None

    sar_page = SarPage(
        svid=svid,
        gst=GST(wn=wn_c, tow=tow // 1000 - 2),
        start_bit=nav_bits[178],
        rlm_id=RLM(nav_bits[179]),
        rlm_data=nav_bits[180:200]
    )

    return sar_page


class PageIterator:
    """
    Abstract class to be implemented by any input format
    """
    def __init__(self):
        pass

    def __iter__(self) -> 'PageIterator':
        return self

    def __next__(self) -> 'SarPage':
        pass


class SBF(PageIterator):

    def __init__(self, path):
        super().__init__()
        self.file = open(path, 'br')
        self.file_pos = self.file.tell()

    def __next__(self) -> 'SarPage':
        page = None

        while header := self.file.read(SBF_HEADER_BYTES):
            if header[:2] == SYNC:
                # Possible block header detected
                length = int.from_bytes(header[6:8], "little")

                if length < SBF_HEADER_BYTES or length % 4 != 0:
                    # Not a block, advance one byte
                    self.file_pos += 1
                    self.file.seek(self.file_pos)
                    continue

                crc = int.from_bytes(header[2:4], "little")
                block = header + self.file.read(length - SBF_HEADER_BYTES)

                if crc != binascii.crc_hqx(block[4:], 0):
                    # Not a block, advance one byte
                    self.file_pos += 1
                    self.file.seek(self.file_pos)
                    continue

                if page := parse_inav(block):
                    self.file_pos = self.file.tell()
                    break

                # It was a valid block, update descriptor and continue
                self.file_pos = self.file.tell()
            else:
                self.file_pos += 1
                self.file.seek(self.file_pos)

        if page is None:
            self.file.close()
            raise StopIteration

        return page


## We connect to the receiver
class SBFLive(PageIterator):

    def __init__(self, host, port):
        super().__init__()

        # Connect to receiver
        self.s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.s.connect((host, port))

    def __next__(self) -> 'SarPage':

        page = None

        while sync := self.s.recv(2, socket.MSG_WAITALL):
            if sync == SYNC:
                header = sync + self.s.recv(6, socket.MSG_WAITALL)

                length = int.from_bytes(header[6:8], "little")
                if length % 4 != 0:
                    continue

                crc = int.from_bytes(header[2:4], "little")
                block = header + self.s.recv(length - 8, socket.MSG_WAITALL)

                if crc != binascii.crc_hqx(block[4:], 0):
                    continue

                if page := parse_inav(block):
                    break

        if page is None:
            raise StopIteration

        return page


## The receiver connects to us
class SBFLiveServer(PageIterator):

    def __init__(self, host, port):
        super().__init__()
        server_s = socket.create_server((host, port), backlog=1, reuse_port=True)
        print(f"Waiting for connection at {host}:{port}...")
        self.s, self.c_ip = server_s.accept()

        def exit_gracefully(sig, frame):
            print(f"You pressed Ctrl+C, closing port and exiting.")
            self.s.shutdown(socket.SHUT_RDWR)
            server_s.shutdown(socket.SHUT_RDWR)
            self.s.close()
            server_s.close()
            exit(0)
        signal.signal(signal.SIGINT, exit_gracefully)

        print(f"Connection accepted from {self.c_ip[0]}:{self.c_ip[1]}! Starting GalileoSARlib...")

    def __next__(self) -> 'SarPage':

        page = None

        while sync := self.s.recv(2, socket.MSG_WAITALL):
            if sync == SYNC:
                header = sync + self.s.recv(6, socket.MSG_WAITALL)

                length = int.from_bytes(header[6:8], "little")
                if length % 4 != 0:
                    continue

                block = header + self.s.recv(length - 8, socket.MSG_WAITALL)
                crc = int.from_bytes(header[2:4], "little")

                if crc != binascii.crc_hqx(block[4:], 0):
                    continue

                if page := parse_inav(block):
                    break

        if page is None:
            raise StopIteration

        return page
