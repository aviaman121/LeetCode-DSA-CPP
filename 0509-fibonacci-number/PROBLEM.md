# Intuition

<!-- Describe your first thoughts on how to solve this problem. -->

# Approach

<!-- Describe your approach to solving the problem. -->

# Complexity

- Time complexity:
- Space complexity:

# Code

```cpp

class Solution {
public:
    int fib(int n) {

        if (n <= 1) {
            return n;
        }

        int a = 0;
        int b = 1;

        for (int i = 2; i <= n; i++) {

            int c = a + b;

            a = b;

            b = c;
        }

        return b;
    }
};
```
