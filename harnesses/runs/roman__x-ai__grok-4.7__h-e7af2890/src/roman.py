"""Roman numerals: to_roman(1994) == "MCMXCIV", from_roman("MCMXCIV") == 1994."""

_PAIRS = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]
_VALUE = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def to_roman(n: int) -> str:
    if not 0 < n < 4000:
        raise ValueError("roman numerals cover 1..3999")
    out = []
    for v, s in _PAIRS:
        while n >= v:
            out.append(s)
            n -= v
    return "".join(out)


def from_roman(s: str) -> int:
    total = 0
    for i, ch in enumerate(s.upper()):
        v = _VALUE[ch]
        if i + 1 < len(s) and _VALUE[s[i + 1].upper()] > v:
            total -= v
        else:
            total += v
    return total


if __name__ == "__main__":
    import sys

    for arg in sys.argv[1:]:
        print(to_roman(int(arg)) if arg.isdigit() else from_roman(arg))
