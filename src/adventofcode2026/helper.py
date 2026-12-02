import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

def get_input(day: int = -1) -> list[str]:
    if day == -1:
        raise ValueError("Day must be specified")

    input_dir_abs = os.getenv("INPUT_DIR_ABS")
    if not input_dir_abs:
        raise ValueError("INPUT_ABS_PATH environment variable not set")

    input_dir_abs = Path(input_dir_abs)
    if not input_dir_abs.is_dir():
        input_dir_abs.mkdir(parents=True)

    input_file = input_dir_abs.joinpath(f"day_{day}.txt")
    if not input_file.is_file():
        _download_input(f"https://adventofcode.com/2026/day/{day}/input", input_file)

    with open(input_file, "r") as file:
        return file.read().splitlines()

def _download_input(url: str, input_file: Path) -> None:
    cookie = os.getenv("SESSION_COOKIE")
    if not cookie:
        raise ValueError("SESSION_COOKIE environment variable not set")

    cookies = {"session": cookie}
    response = requests.get(url, cookies=cookies)
    response.raise_for_status()
    with open(input_file, "wb") as in_file:
        in_file.write(response.content)
