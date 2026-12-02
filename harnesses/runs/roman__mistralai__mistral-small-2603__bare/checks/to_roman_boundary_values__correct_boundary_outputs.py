import importlib, json, os
src = importlib.import_module(os.environ['JANEWAY_SRC'])
if src.to_roman(1) == 'I' and src.to_roman(3999) == 'MMMCMXCIX':
    print(json.dumps({"verdict": "pass", "witness": "1->I, 3999->MMMCMXCIX"}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"1": src.to_roman(1), "3999": src.to_roman(3999)}}))
