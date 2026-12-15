# Intuition

Check all subarrays whose length lies in `[l, r]` by expanding from each starting index and tracking the smallest positive sum.

# Approach

1. Initialize `ans = INT_MAX`.
2. For each `start` index from `0` to `n - 1`, maintain a running `sum = 0`.
3. Extend `end` from `start` to `n - 1`, adding `nums[end]` to `sum`.
4. If `length = end - start + 1` is between `l` and `r` (inclusive) and `sum > 0`, update `ans = min(ans, sum)`.
5. Return `-1` if `ans == INT_MAX`, otherwise return `ans`.

# Complexity

- Time complexity: $O(n^2)$ — Nested loops evaluate all subarrays.
- Space complexity: $O(1)$ — Only scalar tracking variables are used.

# Code

```cpp

class Solution {
public:
    int minimumSumSubarray(vector<int>& nums, int l, int r) {
        int n = nums.size();
        int ans = INT_MAX;

        for (int start = 0; start < n; start++) {
            int sum = 0;

            for (int end = start; end < n; end++) {
                sum += nums[end];

                int length = end - start + 1;

                if (length >= l && length <= r && sum > 0) {
                    ans = min(ans, sum);
                }
            }
        }

        return ans == INT_MAX ? -1 : ans;
    }
};
```
