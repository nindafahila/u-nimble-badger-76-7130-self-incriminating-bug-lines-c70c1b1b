# Self-incriminating bug report, one line.
import os

LINE = (
    "BUG: Hotel app booked me a honeymoon suite for one; I filtered "
    "by 'romantic' and 'no witnesses'"
)


def main():
    # The grader reads entry.txt from the output directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


main()
