# SPEC*

SRC `dc1efe0f58c2fc87b0dc53eec9856e59da312e04be207738e13c8d3f8b71dbb4` · trace head `b75a6fcc23cb09231f6f89063b26e699132fd095f6cb78fa0f6ed539ed7182c4`

> Summary written by the generator from the results; only the claims below were tested.

median.c reads whitespace-separated integers from stdin until end-of-file or a non-integer token, sorts them, and prints the median. For a single element it prints that element. For an even count, the median is computed with integer arithmetic, truncating toward zero. Negative integers and duplicate values are handled correctly. If no integers are read, the program writes an error to stderr and exits with status 1. The claims that the odd-count median is the middle element, that the even-count median is the integer-division average, that the sort comparator overflows on extreme values, and that the even-case sum can overflow were not verified and are not asserted here.

## Corroborated (6)

- **even_median_truncates**: For an even count, the median is computed with integer arithmetic, so it truncates toward zero (e.g., median of {1,2} is 1, not 1.5).  
  `out("1 2") = 1`
- **empty_input_errors**: If no integers are read from stdin, the program writes an error message to stderr and returns exit code 1.  
  `n("") = 0 -> exit_code("") = 1`
- **reads_until_eof_or_nonint**: The program reads integers until it encounters end-of-file or a token that does not parse as an integer, ignoring any trailing non-integer text.  
  `forall x0. out(x0) = out(prefix_ints(x0))`
- **single_element**: For a single integer input, the program prints that integer as the median.  
  `forall x0. out(x0) = x0`
- **duplicates_handled**: Duplicate values in the input are treated as separate elements and do not affect the median computation beyond their sorted positions.  
  `out("5 5 5") = 5`
- **negative_integers**: Negative integers are handled correctly in both the odd and even median cases.  
  `out("-3 -1 0 2 4") = 0`

## Ill-formed (4)

- **odd_median_is_middle**: When the input contains an odd number of integers, the program prints the middle element of the sorted list.  
  `forall s. n(s) % 2 = 1 -> out(s) = sorted_at(s, n(s) / 2)`: unexpected character '%'
- **even_median_is_int_avg**: When the input contains an even number of integers, the program prints the integer-division average of the two middle elements of the sorted list.  
  `forall s. n(s) % 2 = 0 & n(s) > 0 -> out(s) = (sorted_at(s, n(s) / 2 - 1) + sorted_at(s, n(s) / 2)) / 2`: unexpected character '%'
- **comparator_overflow**: The sort comparator uses subtraction (x - y), which overflows for extreme int values, so the sort order can be incorrect when the input contains both very large and very small integers.  
  `exists s. n(s) >= 2 & (sorted_at(s, 0) > sorted_at(s, n(s) - 1)) -> out(s) != sorted_at(s, n(s) / 2)`: unexpected character '-'
- **even_sum_overflow**: When the two middle elements in the even case are both large positive (or both large negative) integers whose sum overflows int, the printed median is undefined.  
  `exists s. n(s) % 2 = 0 & sorted_at(s, n(s)/2 - 1) > 0 & sorted_at(s, n(s)/2) > 0 & sorted_at(s, n(s)/2 - 1) + sorted_at(s, n(s)/2) > 2147483647 -> true`: unexpected character '%'
