from logging import exception

import pytest

from iot_platform.domain.devices.temperature_sensor import TemperatureSensor
from iot_platform.simulation.device_simulator import DeviceSimulator
from iot_platform.tests.units.simulation.tools_device_simulation import GenerateParameters, GenerateSimulations, Cases
from tools.TestStepsVerificator.StepsVerficator import TesStepsVerifcator


@pytest.mark.parametrize("data", [params.value for params in GenerateParameters])
def test_device_simulator(data: GenerateSimulations ):

    test = TesStepsVerifcator()
    
    try:

        sensor = TemperatureSensor(
            device_id=data.device_id,
            name=data.name,
            is_active=True
        )

        simulator = DeviceSimulator()

        readings = simulator.generate_readings(device=sensor, count=data.count)

    except  Exception as e :
        if data.case  == Cases.countIsAStr:
            if isinstance(e, TypeError):
                test.add_test(condition= True, fail_msg=f'e != Type Error')
                assert test.received_results == test.expected_results
        if data.case != Cases.countIsAStr:
            test.add_test(condition=False, fail_msg=f'not expected error happended {e}')

    assert test.received_results == test.expected_results