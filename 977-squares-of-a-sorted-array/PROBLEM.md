# Intuition

Since `nums` is sorted, the largest squared values must come from either the leftmost (most negative) or rightmost (most positive) element, so we can fill the result from back to front.

# Approach

1. Allocate `res` of size `nums.size()` and initialize `left = 0`, `right = nums.size() - 1`.
2. Iterate `i` from `nums.size() - 1` down to `0`.
3. Compare `abs(nums[left])` and `abs(nums[right])`: place the larger square at `res[i]` and move the corresponding pointer inward.
4. Return `res`.

# Complexity

- Time complexity: $O(n)$ — Single pass filling the output array from right to left.
- Space complexity: $O(n)$ — Output vector `res` of size $n$ ($O(1)$ extra auxiliary space).

# Code

```cpp
class Solution {
public:
    vector<int> sortedSquares(vector<int>& nums) {
        vector<int> res(nums.size(), 0);
        int left = 0;
        int right = nums.size() - 1;

        for (int i = nums.size() - 1; i >= 0; i--) {
            if (abs(nums[left]) > abs(nums[right])) {
                res[i] = nums[left] * nums[left];
                left++;
            } else {
                res[i] = nums[right] * nums[right];
                right--;
            }
        }
        return res;        
    }
};
```
