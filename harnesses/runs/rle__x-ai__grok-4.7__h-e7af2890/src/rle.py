"""Run-length encoding: "aaab" -> "3a1b"."""


def encode(s: str) -> str:
    out = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append(f"{j - i}{s[i]}")
        i = j
    return "".join(out)


def decode(s: str) -> str:
    out = []
    n = ""
    for ch in s:
        if ch.isdigit():
            n += ch
        else:
            out.append(ch * int(n))
            n = ""
    return "".join(out)


if __name__ == "__main__":
    import sys

    mode, text = sys.argv[1], sys.stdin.read()
    sys.stdout.write(encode(text) if mode == "encode" else decode(text))
