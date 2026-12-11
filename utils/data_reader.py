import json
from pathlib import Path

ROOT_DIR = Path(__name__).resolve().parent

def read_json(filename):
    file_path = ROOT_DIR/"test_data"/filename
    with open(file_path,encoding="utf-8") as file:
        return json.load(file)