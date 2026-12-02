import builtins, contextlib, importlib.util, io, json, os, runpy, sys
from pathlib import Path
p = Path(os.environ['JANEWAY_SRC']) / 'roman.py'
s = importlib.util.spec_from_file_location('roman_probe', p)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
x = '\u00b2'
actual_int = builtins.int
conversion_errors = []
def observe_int(*args, **kwargs):
    try:
        return actual_int(*args, **kwargs)
    except ValueError as e:
        if args == (x,):
            conversion_errors.append(e)
        raise
saved_argv = sys.argv
out = io.StringIO()
w = {'argument': x}
try:
    sys.argv = [str(p), x]
    with contextlib.redirect_stdout(out):
        runpy.run_path(str(p), run_name='__main__', init_globals={'int': observe_int})
except (Exception, SystemExit) as e:
    w['exception'] = type(e).__name__
    ok = any(e is recorded for recorded in conversion_errors)
else:
    ok = False
finally:
    sys.argv = saved_argv
w['int_value_error_escaped'] = ok
w['stdout'] = out.getvalue()[:100]
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': w}))