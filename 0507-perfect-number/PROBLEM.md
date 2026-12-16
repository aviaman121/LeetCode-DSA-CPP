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
    bool checkPerfectNumber(int num) {

        int sum = 0;

        for (int i = 1; i < num; i++) {

            if (num % i == 0) {

                sum = sum + i;
            }
        }

        return sum == num;
    }
};
```
