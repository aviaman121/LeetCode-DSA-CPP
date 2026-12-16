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
    int commonFactors(int a, int b) {

        int count = 0;

        for (int i = 1; i <= min(a, b); i++) {

            if (a % i == 0 && b % i == 0) {

                count++;
            }
        }

        return count;
    }
};
```
