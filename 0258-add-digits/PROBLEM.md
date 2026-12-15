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
    int addDigits(int num) {

        while (num >= 10) {

            int sum = 0;

            while (num > 0) {

                int digit = num % 10;

                sum = sum + digit;

                num = num / 10;
            }

            num = sum;
        }

        return num;
    }
};
```
