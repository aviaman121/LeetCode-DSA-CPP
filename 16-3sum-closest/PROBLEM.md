# Intuition

Sort the array so that for each fixed first element, two pointers can adjust the triplet sum toward `target` and track the closest sum seen.

# Approach

1. Sort `nums` and initialize `closestSum = nums[0] + nums[1] + nums[2]`.
2. For each index `i` from `0` to `n - 3`, set `left = i + 1` and `right = n - 1`.
3. Compute `sum = nums[i] + nums[left] + nums[right]` and update `closestSum` if `abs(sum - target) < abs(closestSum - target)`.
4. Return `sum` immediately if `sum == target`; otherwise increment `left` if `sum < target` or decrement `right` if `sum > target`.
5. Return `closestSum` after all iterations.

# Complexity

- Time complexity: $O(n^2)$ — Sorting takes $O(n \log n)$, and the nested two-pointer search takes $O(n^2)$.
- Space complexity: $O(1)$ auxiliary space (excluding sorting stack space).

# Code

```cpp

class Solution {
public:
    int threeSumClosest(vector<int>& nums, int target) {
        sort(nums.begin(), nums.end());

        int n = nums.size();
        int closestSum = nums[0] + nums[1] + nums[2];

        for (int i = 0; i < n - 2; i++) {
            int left = i + 1;
            int right = n - 1;

            while (left < right) {
                int sum = nums[i] + nums[left] + nums[right];

                if (abs(sum - target) < abs(closestSum - target)) {
                    closestSum = sum;
                }

                if (sum == target) {
                    return sum;
                }
                else if (sum < target) {
                    left++;
                }
                else {
                    right--;
                }
            }
        }

        return closestSum;
    }
};
```
