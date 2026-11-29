from collections import defaultdict

from iot_platform.domain.devices.temperature_sensor import TemperatureSensor
from iot_platform.domain.models.sensor_reading import SensorReading
from iot_platform.simulation.device_simulator import DeviceSimulator


class JsonSerializer:
    @staticmethod
    def extract_obj_to_the_json_file(data_sets: list[SensorReading] or SensorReading) -> dict:
        json_dict: dict[str, list[dict]] = defaultdict(list)
        for index, data in enumerate(data_sets):
            json_dict[data.name].append({
                "device_id": data.device_id,
                "metric": data.metric,
                "value": data.value,
                "unit": data.unit,
                "timestamp": data.timestamp,
            })

        return json_dict



if __name__ == '__main__':
    sensor = TemperatureSensor(
        device_id="TEMP-001",
        name="temp_sensor",
        is_active=True
    )

    simulator = DeviceSimulator()

    readings = simulator.generate_readings(device=sensor, count=100)

    JsonSerializer.extract_obj_to_the_json_file(data_sets = readings)
    pass

