"""One-line outage alert entry."""

import os

TEXT = "Intern Has Root (he's very confident)"


def write_entry():
    words = TEXT.split("(", 1)[0].split()
    if len(words) != 3 or len(TEXT) > 140:
        raise ValueError("alert form")
    chosen = os.environ.get("ENTRY_OUT")
    if chosen:
        with open(chosen, "w", encoding="utf-8") as stream:
            stream.write(TEXT + "\n")
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        folder = os.environ["MAKEFUN_OUTPUT_DIR"]
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as stream:
            stream.write(TEXT + "\n")
    else:
        print(TEXT, flush=True)


write_entry()
