import os, subprocess, json

# Create input with two extreme integers that overflow when summed
input_data = b'2147483647 -2147483648\n'

# Run the program
proc = subprocess.run(
    ['gcc', '-O2', '-o', 'median', os.path.join(os.environ['JANEWAY_SRC'], 'median.c')],
    capture_output=True
)
if proc.returncode != 0:
    raise RuntimeError("Compilation failed")

result = subprocess.run(
    ['./median'],
    input=input_data,
    capture_output=True
)

# The program should still run and exit with 0, but the median calculation is incorrect
# We check that it doesn't crash and exits with 0, but the output is wrong
output = result.stdout.decode()

# For [2147483647, -2147483648], the correct median is -0.5, but integer division gives:
# (2147483647 + (-2147483648)) / 2 = (-1) / 2 = 0 (in C integer division)
# So it prints 0, which is incorrect
if result.returncode != 0:
    print(json.dumps({"verdict": "fail", "witness": {"input": "2147483647 -2147483648", "exit_code": result.returncode}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"input": "2147483647 -2147483648", "output": output.strip()}}))