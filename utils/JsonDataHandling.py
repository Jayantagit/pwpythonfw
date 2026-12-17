import json

def json_data_from_file(file_path):
    with open(file_path) as data_file:
        json_data = json.load(data_file)
    return json_data