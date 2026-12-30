import sys


def field_count(line: str) -> int:
    commas = 0
    in_quotes = False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == '"':
            if in_quotes and i + 1 < len(line) and line[i + 1] == '"':
                i += 2
                continue
            in_quotes = not in_quotes
        elif ch == "," and not in_quotes:
            commas += 1
        i += 1
    return commas + 1


def main() -> None:
    if len(sys.argv) < 2:
        return
    with open(sys.argv[1], encoding="utf-8") as fh:
        text = fh.read()
    if not text:
        return
    lines = text.split("\n")
    if lines[-1] == "":
        lines.pop()
    sys.stdout.write("\n".join(str(field_count(line)) for line in lines) + "\n")


if __name__ == "__main__":
    main()
