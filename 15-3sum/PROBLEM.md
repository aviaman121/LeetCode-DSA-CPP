# Intuition

Sorting the array lets us fix one element and use the two-pointer technique on the remaining subarray while easily skipping duplicate values.

# Approach

1. Sort `nums` in ascending order.
2. Loop `i` from `0` to `n - 3`, skipping duplicate `nums[i]` values.
3. Set `left = i + 1` and `right = n - 1`, and compute `sum = nums[i] + nums[left] + nums[right]`.
4. If `sum == 0`, record the triplet, move both pointers inward, and skip duplicate values on `left` and `right`.
5. If `sum < 0`, increment `left`; otherwise, decrement `right`.

# Complexity

- Time complexity: $O(n^2)$ — Sorting takes $O(n \log n)$, followed by an $O(n)$ loop with an $O(n)$ two-pointer scan.
- Space complexity: $O(1)$ auxiliary space (excluding the output list and sorting stack space).

# Code

```cpp

class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        vector<vector<int>> ans;
        int n = nums.size();

        sort(nums.begin(), nums.end());

        for (int i = 0; i < n - 2; i++) {
            if (i > 0 && nums[i] == nums[i - 1])
                continue;

            int left = i + 1;
            int right = n - 1;

            while (left < right) {
                int sum = nums[i] + nums[left] + nums[right];

                if (sum == 0) {
                    ans.push_back({nums[i], nums[left], nums[right]});

                    left++;
                    right--;

                    while (left < right && nums[left] == nums[left - 1])
                        left++;

                    while (left < right && nums[right] == nums[right + 1])
                        right--;
                }
                else if (sum < 0) {
                    left++;
                }
                else {
                    right--;
                }
            }
        }

        return ans;
    }
};
```
