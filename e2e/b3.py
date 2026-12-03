"""BLAKE3-256 in pure Python (reference algorithm, unkeyed), so e2e needs no packages."""
IV = [0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19]
PERM = [2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8]
START, END, PARENT, ROOT = 1, 2, 4, 8
M = 0xFFFFFFFF


def _g(s, a, b, c, d, x, y):
    s[a] = (s[a] + s[b] + x) & M
    s[d] = ((s[d] ^ s[a]) >> 16 | (s[d] ^ s[a]) << 16) & M
    s[c] = (s[c] + s[d]) & M
    s[b] = ((s[b] ^ s[c]) >> 12 | (s[b] ^ s[c]) << 20) & M
    s[a] = (s[a] + s[b] + y) & M
    s[d] = ((s[d] ^ s[a]) >> 8 | (s[d] ^ s[a]) << 24) & M
    s[c] = (s[c] + s[d]) & M
    s[b] = ((s[b] ^ s[c]) >> 7 | (s[b] ^ s[c]) << 25) & M


def _compress(cv, block, counter, length, flags):
    m = [int.from_bytes(block[i : i + 4], "little") for i in range(0, 64, 4)]
    s = cv[:] + IV[:4] + [counter & M, counter >> 32 & M, length, flags]
    for r in range(7):
        for i, (a, b, c, d) in enumerate([(0, 4, 8, 12), (1, 5, 9, 13), (2, 6, 10, 14), (3, 7, 11, 15),
                                          (0, 5, 10, 15), (1, 6, 11, 12), (2, 7, 8, 13), (3, 4, 9, 14)]):
            _g(s, a, b, c, d, m[2 * i], m[2 * i + 1])
        m = [m[p] for p in PERM]
    return [s[i] ^ s[i + 8] for i in range(8)]


def _chunk(chunk, counter):
    """The chunk's last compression, unfinalised: (cv, block, counter, length, flags)."""
    blocks = [chunk[i : i + 64] for i in range(0, len(chunk), 64)] or [b""]
    cv = IV
    for i, b in enumerate(blocks[:-1]):
        cv = _compress(cv, b, counter, 64, START if i == 0 else 0)
    last = blocks[-1]
    return cv, last.ljust(64, b"\0"), counter, len(last), (START if len(blocks) == 1 else 0) | END


def _tree(chunks, offset):
    if len(chunks) == 1:
        return _chunk(chunks[0], offset)
    k = 1 << (len(chunks) - 1).bit_length() - 1
    left, right = _tree(chunks[:k], offset), _tree(chunks[k:], offset + k)
    words = _compress(*left[:4], left[4]) + _compress(*right[:4], right[4])
    return IV, b"".join(w.to_bytes(4, "little") for w in words), 0, 64, PARENT


def b3(data: bytes) -> bytes:
    cv, block, counter, length, flags = _tree([data[i : i + 1024] for i in range(0, len(data), 1024)] or [b""], 0)
    return b"".join(w.to_bytes(4, "little") for w in _compress(cv, block, counter, length, flags | ROOT))


if __name__ == "__main__":
    assert b3(b"").hex() == "af1349b9f5f9a1a6a0404dea36dcc9499bcb25c9adc112b7cc9a93cae41f3262"
    assert b3(bytes(i % 251 for i in range(3073))).hex() == "7124b49501012f81cc7f11ca069ec9226cecb8a2c850cfe644e327d22d3e1cd3"
    print("ok")
