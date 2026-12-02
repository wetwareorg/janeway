import os, sys, subprocess, importlib.util, json
src_dir = os.environ['JANEWAY_SRC']
rle_path = os.path.join(src_dir, 'rle.py')
spec = importlib.util.spec_from_file_location('rle', rle_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

# Check if both CLI and decode fail consistently or if one succeeds while the other fails
func_raised = False
try:
    f_out = rle.decode('a')
except ValueError:
    func_raised = True

proc = subprocess.run([sys.executable, rle_path, 'decode'], input=b'a', capture_output=True)
cli_failed = (proc.returncode != 0 and b'ValueError' in proc.stderr)

if func_raised != cli_failed:
    print(json.dumps({'verdict': 'fail', 'witness': {'func_raised': func_raised, 'returncode': proc.returncode}}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'func_raised': func_raised, 'cli_returncode': proc.returncode}}))
