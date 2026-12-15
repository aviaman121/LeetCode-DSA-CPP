# Intuition

Pop digits from `x` one by one and push them onto `rev`, checking for 32-bit signed integer overflow before multiplying by 10.

# Approach

1. Initialize `rev = 0`.
2. While `x != 0`, extract `digit = x % 10` and divide `x /= 10`.
3. Before updating `rev`, return `0` if `rev > INT_MAX / 10` (or `rev == INT_MAX / 10 && digit > 7`) or `rev < INT_MIN / 10` (or `rev == INT_MIN / 10 && digit < -8`).
4. Update `rev = rev * 10 + digit` and return `rev` when done.

# Complexity

- Time complexity: $O(\log_{10} |x|)$ — Processes each decimal digit of `x` once (at most 10 digits).
- Space complexity: $O(1)$ — Only scalar integer variables are used.

# Code

```cpp
class Solution {
public:
    int reverse(int x) {

        int rev = 0;

        while (x != 0) {

            int digit = x % 10;

            x = x / 10;

            if (rev > INT_MAX / 10 ||
                (rev == INT_MAX / 10 && digit > 7)) {
                return 0;
            }

            if (rev < INT_MIN / 10 ||
                (rev == INT_MIN / 10 && digit < -8)) {
                return 0;
            }

            rev = rev * 10 + digit;
        }

        return rev;
    }
};
```
