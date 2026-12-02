import json, os, random, subprocess, sys, importlib.util, pathlib

SRC = os.environ["JANEWAY_SRC"]

# Load the module
spec = importlib.util.spec_from_file_location("intervals", os.path.join(SRC, "intervals.js"))
intervals = importlib.util.module_from_spec(spec)
spec.loader.exec_module(intervals)

# Test with NaN interval
result = intervals.total([[float('nan'), 5]])

if not (result >= 0):
    print(json.dumps({"verdict": "fail", "witness": [[float('nan'), 5]]}))
else:
    print(json.dumps({"verdict": "pass", "witness": "no counterexample found"}))
