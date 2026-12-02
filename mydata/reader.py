from pathlib import Path

def read_information():
    file_path = Path(__file__).parent.parent / "data" / "information.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        message = file.read()

    print(message)
