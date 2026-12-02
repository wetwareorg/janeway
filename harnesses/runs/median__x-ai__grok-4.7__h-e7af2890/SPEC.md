# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `58517ca7125060704a94175b0c1bb0c34027836fe43199fcbda0e97f66702f93`

> Summary written by the generator from the results; only the claims below were tested.

All twelve claims survived with no counterexamples, so nothing was refuted. With no integer on stdin (including whitespace only) the process writes exactly the line median: no input to stderr, writes nothing to stdout, and exits 1; status 1 occurs exactly when that stderr line is produced. Otherwise it exits 0. Inputs 9 1 5 and 1 3 2 print the sorted middle values 5 and 2. Even counts print the integer quotient of the two middle values: 1 and 2 yield 1, -3 and -1 yield -2, and 1 and 4 yield 2, which is not an input. After the first non-integer token later tokens are ignored, so 1 2 foo 3 is treated as 1 and 2. Seventeen ones still print 1.

## Corroborated (12)

- **no_ints_exit**: If stdin yields no integer, the process exits with status 1.  
  `forall x0. (no_integers(x0) -> exit_status(x0) = 1)`
- **no_ints_stderr**: If stdin yields no integer, stderr is exactly the line median: no input.  
  `forall x0. (no_integers(x0) -> stderr(x0) = "median: no input\n")`
- **exit1_empty_stdout**: A status-1 run writes nothing to stdout.  
  `forall x0. (exit_status(x0) = 1 -> stdout(x0) = "")`
- **exit1_iff_message**: Status 1 occurs exactly when stderr is the no-input message.  
  `forall x0. (exit_status(x0) = 1 <-> stderr(x0) = "median: no input\n")`
- **odd_middle_sorted**: The values 9, 1 and 5 print 5, the middle value after sorting rather than the middle input position.  
  `stdout("9 1 5") = "5\n" & exit_status("9 1 5") = 0`
- **example_one_three_two**: The input 1 3 2 prints 2 and exits 0.  
  `stdout("1 3 2") = "2\n" & exit_status("1 3 2") = 0`
- **even_trunc_toward_zero**: The even-count median of 1 and 2 is the truncating quotient 1, not 2 or a fraction.  
  `stdout("1 2") = "1\n"`
- **neg_even_toward_zero**: The even-count median of -3 and -1 is -2 because the sum is divided toward zero.  
  `stdout("-3 -1") = "-2\n"`
- **even_not_an_element**: The even-count median of 1 and 4 is 2, which is not one of the inputs.  
  `stdout("1 4") = "2\n"`
- **stops_at_non_integer**: After scanf fails, later tokens are ignored, so 1 2 foo 3 is treated as only 1 and 2.  
  `stdout("1 2 foo 3") = "1\n" & exit_status("1 2 foo 3") = 0`
- **whitespace_is_no_input**: Whitespace alone is no input: stderr gets the no-input line and the status is 1.  
  `stderr(" \t\n") = "median: no input\n" & exit_status(" \t\n") = 1`
- **grows_past_initial_cap**: Seventeen ones still print 1, so the array grows past its initial capacity of 16.  
  `stdout("1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1") = "1\n" & exit_status("1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1") = 0`
