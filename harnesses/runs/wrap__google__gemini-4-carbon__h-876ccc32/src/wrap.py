"""Greedy word wrap: wrap(text, width) splits text into lines of at most width characters."""


def wrap(text: str, width: int) -> list[str]:
    if width < 1:
        raise ValueError("width must be positive")
    lines, line = [], ""
    for word in text.split():
        if not line:
            line = word
        elif len(line) + 1 + len(word) <= width:
            line += " " + word
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def fill(text: str, width: int) -> str:
    return "\n".join(wrap(text, width))


if __name__ == "__main__":
    import sys

    print(fill(sys.stdin.read(), int(sys.argv[1]) if len(sys.argv) > 1 else 70))
