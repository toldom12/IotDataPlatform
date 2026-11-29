from enum import Enum, StrEnum
from typing import NamedTuple


class GenerateSimulations(NamedTuple):
    device_id: str
    name: str
    is_active: bool
    count: int = 1
    case : str  = ''


class Cases(StrEnum):
    EverithinkOK = 'EverithinkOK'
    DeviceIsNotADevice = 'DeviceIsNotADevice'
    countIsAStr = 'countIsAStr'
    countIsABool = 'countIsABool'
    countIsANegative = 'countIsANegative'
    countEqualZero = 'countEqualZero'


#TODO : not finished
class GenerateParameters(Enum):
    test_1 = GenerateSimulations(device_id="TEMP-001",name="Living Room",is_active=True, count = 100,
                                 case=Cases.EverithinkOK)
    test_2 = GenerateSimulations(device_id="TEMP-001",name="Living Room",is_active=True, count = 'hi',
                                 case =Cases.countIsAStr)
