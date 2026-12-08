import json
from pathlib import Path

from core6 import process

INPUT_FILE = "input.json"
OUTPUT_FILE = "output.json"


def read_text(name):
    # Читает весь текст файла в кодировке UTF-8
    return Path(name).read_text(encoding="utf-8")


def write_text(name, text):
    # Записывает текст в файл и закрывает его средствами Path
    Path(name).write_text(text, encoding="utf-8")


def main():
    data = json.loads(read_text(INPUT_FILE))
    result = process(data)
    write_text(OUTPUT_FILE, json.dumps(result, ensure_ascii=False, indent=2))
    print("Результат записан в", OUTPUT_FILE)


if __name__ == "__main__":
    main()
