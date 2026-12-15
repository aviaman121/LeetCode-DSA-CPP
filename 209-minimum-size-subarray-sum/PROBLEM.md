# Intuition

Since all elements are positive, expanding a sliding window increases the sum and shrinking it from the left finds the shortest valid subarray.

# Approach

1. Initialize `left = 0`, `sum = 0`, and `minLength = INT_MAX`.
2. Expand the window by iterating `right` over `nums` and adding `nums[right]` to `sum`.
3. While `sum >= target`, update `minLength = min(minLength, right - left + 1)`, subtract `nums[left]`, and increment `left`.
4. Return `0` if `minLength == INT_MAX`, otherwise return `minLength`.

# Complexity

- Time complexity: $O(n)$ — Each element is added to and removed from the window at most once.
- Space complexity: $O(1)$ — Only scalar variables are used.

# Code

```cpp

class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        int left = 0;
        int sum = 0;
        int minLength = INT_MAX;

        for (int right = 0; right < nums.size(); right++) {
            sum += nums[right];

            while (sum>= target) {
                int length = right - left + 1;
                minLength = min(minLength, length);

                sum -= nums[left];
                left++;
            }
        }
  
        return minLength == INT_MAX ? 0 : minLength;
    }
};
```
