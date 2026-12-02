import importlib.util, os, json

src_dir = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("wrap", os.path.join(src_dir, "wrap.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def words_in_order(lines):
    return [w for line in lines for w in line.split()]

test_cases = [
    ("hello world foo bar", 5),
    ("", 10),
    ("single", 3),
    ("a b c d e f g h i j", 2),
    ("héllo wörld", 5),
    ("a  b   c\t\td", 3),
]

failures = []
for text, width in test_cases:
    result = mod.wrap(text, width)
    out_words = words_in_order(result)
    in_words = text.split()
    if out_words != in_words:
        failures.append({"text": text, "width": width, "in": in_words, "out": out_words})

if failures:
    print(json.dumps({"verdict": "fail", "witness": failures[0]}))
else:
    print(json.dumps({"verdict": "pass", "witness": [f"{t!r} w={w}" for t, w in test_cases]}))
