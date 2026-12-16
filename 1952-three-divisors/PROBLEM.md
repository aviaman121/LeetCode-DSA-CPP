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
    bool isThree(int n) {

        int count = 0;

        for (int i = 1; i <= n; i++) {

            if (n % i == 0) {

                count++;
            }
        }

        return count == 3;
}
          
};
```
