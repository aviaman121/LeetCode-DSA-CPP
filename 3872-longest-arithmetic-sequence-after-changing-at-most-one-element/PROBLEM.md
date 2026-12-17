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
    int longestArithmetic(vector<int>& nums) {
        int n = nums.size();

        if (n <= 2) {
            return n;
        }

        vector<int> left(n, 1);
        vector<int> right(n, 1);

        left[1] = 2;
        right[n - 2] = 2;

        for (int i = 2; i < n; i++) {
            if (1LL * nums[i] - nums[i - 1] ==
                1LL * nums[i - 1] - nums[i - 2]) {

                left[i] = left[i - 1] + 1;
            }
            else {
                left[i] = 2;
            }
        }

        for (int i = n - 3; i >= 0; i--) {
            if (1LL * nums[i + 1] - nums[i] ==
                1LL * nums[i + 2] - nums[i + 1]) {

                right[i] = right[i + 1] + 1;
            }
            else {
                right[i] = 2;
            }
        }

        int ans = 2;

        for (int i = 0; i < n; i++) {

            if (i > 0) {
                ans = max(ans, left[i - 1] + 1);
            }

            if (i < n - 1) {
                ans = max(ans, right[i + 1] + 1);
            }

            if (i > 0 && i < n - 1) {

                long long gap =
                    1LL * nums[i + 1] - nums[i - 1];

                if (gap % 2 != 0) {
                    continue;
                }

                long long d = gap / 2;

                int l = 1;
                int r = 1;

                if (i >= 2 &&
                    1LL * nums[i - 1] - nums[i - 2] == d) {
                    l = left[i - 1];
                }

                if (i + 2 < n &&
                    1LL * nums[i + 2] - nums[i + 1] == d) {
                    r = right[i + 1];
                }

                ans = max(ans, l + 1 + r);
            }
        }

        return ans;
    }
};
```
