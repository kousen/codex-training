import json
import os
from collections.abc import Iterable
from typing import Any

Record = dict[str, Any]


def process(d: Iterable[Record], t: str | None) -> list[Record]:
    if t == 'filter':
        return [record for record in d if record['status'] == 'active']
    if t == 'transform':
        return [
            {**record, 'processed': True, 'timestamp': '2024-01-01'}
            for record in d
        ]
    if t == 'validate':
        return [
            record for record in d
            if 'id' in record and 'name' in record
            and len(record['name']) > 0 and record['id'] > 0
        ]
    return []


def load_and_process(f: str | os.PathLike[str], t: str | None) -> list[Record]:
    try:
        with open(f, 'r') as source:
            data = json.load(source)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return []
    return process(data, t)


def save_results(data: object, filename: str | os.PathLike[str]) -> None:
    serialized = json.dumps(data)
    with open(filename, 'w') as destination:
        destination.write(serialized)


def main() -> None:
    # hardcoded paths
    input_file = '/tmp/input.json'
    output_file = '/tmp/output.json'
    
    if os.path.exists(input_file):
        data = load_and_process(input_file, 'filter')
        data = process(data, 'transform')
        data = process(data, 'validate')
        save_results(data, output_file)
        print('Done! Processed ' + str(len(data)) + ' items')
    else:
        print('File not found')

if __name__ == '__main__':
    main()
