# Intuition

Extract each decimal digit one by one using modulo and integer division, updating both the running product and sum.

# Approach

1. Initialize `product = 1` and `sum = 0`.
2. While `n > 0`, take `digit = n % 10`, multiply `product *= digit`, add `sum += digit`, and divide `n /= 10`.
3. Return `product - sum`.

# Complexity

- Time complexity: $O(\log_{10} n)$ — The loop runs once per decimal digit of `n`.
- Space complexity: $O(1)$ — Only a constant number of integer variables are used.

# Code

```cpp
class Solution {
public:
    int subtractProductAndSum(int n) {
        int product = 1, sum = 0;

        while (n > 0) {
            int digit = n % 10;
            product *= digit;
            sum += digit;
            n /= 10;
        }

        return product - sum;
    }
};
```
