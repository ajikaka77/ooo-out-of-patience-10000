import os
from pathlib import Path

ENTRY = "I am out of office. The last of 10,000 prompts made me reformat a merger contract as a limerick. Your request has been escalated to /dev/null.\n"


def output_path() -> Path:
    if os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    return Path("entry.txt")


output_path().write_text(ENTRY)
