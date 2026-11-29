from pathlib import Path

from iot_platform.domain.models.sensor_reading import SensorReading
from storage.json.json_serializer import JsonSerializer


class EmptyJsonFile(Exception):
    pass

path = Path('json_files')

path = path / 'measurements.json'

class JsonWriter:
    @staticmethod
    def write_data_to_the_json(data_sets: list[SensorReading] or SensorReading):
        data_to_write = JsonSerializer.extract_obj_to_the_json_file(data_sets=data_sets)
        if not data_to_write:
            raise EmptyJsonFile(f'data to write is empty, data : {data_to_write}')

        with open(path, 'a+') as f:
            for index, data  in enumerate(data_to_write):
                f.write(data)
                pass










if __name__ == "__main__":
    pass