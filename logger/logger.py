import datetime
from pathlib import Path

current_file = Path(__file__).resolve()
log_file = Path(__file__).resolve().parent / "log.txt"
log_yes_no = False # Hey there developer! Set this to True in case debugging
def log(message, info="info"):
    if log_yes_no:
        text = f"[{current_file}] {info.upper()} | {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}: {message}"
        print(text)
        with open(log_file, "a") as f:
            f.write(f"{text}\n")