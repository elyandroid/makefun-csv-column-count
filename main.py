"""Count CSV fields per line, honoring quoted commas and doubled quotes."""

import os
import re

QUOTED = re.compile(rb'"(?:[^"]|"")*(?:"|$)')


def field_count(line):
    outside = QUOTED.sub(b"", line)
    return outside.count(b",") + 1


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    answers = [str(field_count(line)) for line in lines]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "w", encoding="utf-8") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
