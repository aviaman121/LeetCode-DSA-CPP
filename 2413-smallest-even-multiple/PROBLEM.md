# Intuition

If `n` is already even, it is the smallest multiple of both `2` and `n`; otherwise, multiplying `n` by `2` gives the smallest even multiple.

# Approach

1. Check if `n % 2 == 0`.
2. Return `n` if true, or `n * 2` if false.

# Complexity

- Time complexity: $O(1)$ — Constant-time modulo and multiplication.
- Space complexity: $O(1)$ — No extra memory used.

# Code

```cpp
class Solution {
public:
    int smallestEvenMultiple(int n) {
        return (n % 2 == 0) ? n : n * 2;
    }
};
```
