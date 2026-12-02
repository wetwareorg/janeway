import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

# First check all 6 standard C whitespace characters across >16 tokens
c_ws_input = '10\t20\n30\r40\v50\f60   70\n\n80\t\r\n90'
p = subprocess.run(['./median'], input=c_ws_input.encode('utf-8'), capture_output=True, timeout=5)
if p.returncode != 0 or p.stdout != b'50\n':
    print(json.dumps({'verdict': 'fail', 'witness': {'input': c_ws_input, 'stdout': p.stdout.decode('latin1')}}))
    raise SystemExit(0)

# Now test Unicode whitespace U+00A0 (NO-BREAK SPACE) in C.UTF-8:
# '10\u00a020\u00a030' has 3 integers separated by whitespace in Unicode,
# if all 3 are consumed median is 20; if scanf stops at U+00A0, only 10 is consumed -> median 10!
u_ws_input = '10\u00a020\u00a030'
pu = subprocess.run(['./median'], input=u_ws_input.encode('utf-8'), capture_output=True, timeout=5)
if pu.returncode != 0 or pu.stdout != b'20\n':
    print(json.dumps({
        'verdict': 'fail',
        'witness': {
            'input_repr': repr(u_ws_input),
            'rc': pu.returncode,
            'got_stdout': pu.stdout.decode('latin1'),
            'expected_stdout': '20\n'
        }
    }))
    raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': 'ascii_and_unicode_ws'}))
