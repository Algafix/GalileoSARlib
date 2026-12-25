from enum import IntEnum, Enum

class RLM(IntEnum):
    SHORT_RLM = 0
    LONG_RLM = 1

class MESSAGE_CODES(Enum):
    ACK_SERVICE     = '0001'
    TEST_SERVICE    = '1111'
    EWSS            = '0101'
    SPARE           = 'spare'
    @classmethod
    def _missing_(cls, value):
        return cls.SPARE