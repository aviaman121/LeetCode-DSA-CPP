# 16. 3Sum Closest

- **Problem ID:** 16
- **Title:** 3Sum Closest
- **Difficulty:** Medium
- **Topics:** Arrays (LeetCode: Array), Two Pointers, Sorting
- **Official LeetCode link:** [3sum-closest](https://leetcode.com/problems/3sum-closest/)

## Problem statement

You are given an integer array nums of length n and an integer target.



Find three integers at distinct indices in nums such that the sum is closest to target.



Return the sum of the three integers.



You may assume that each input would have exactly one solution.



 


Example 1:



Input: nums = [-1,2,1,-4], target = 1
Output: 2
Explanation: The sum that is closest to the target is 2. (-1 + 2 + 1 = 2).



Example 2:



Input: nums = [0,0,0], target = 1
Output: 0
Explanation: The sum that is closest to the target is 0. (0 + 0 + 0 = 0).



 


Constraints:




	3 <= nums.length <= 500
	-1000 <= nums[i] <= 1000
	-104 <= target <= 104

## Examples

```text
Input: nums = [-1,2,1,-4], target = 1
Output: 2
Explanation: The sum that is closest to the target is 2. (-1 + 2 + 1 = 2).
```

```text
Input: nums = [0,0,0], target = 1
Output: 0
Explanation: The sum that is closest to the target is 0. (0 + 0 + 0 = 0).
```

## Constraints

- `3 <= nums.length <= 500`
- `-1000 <= nums[i] <= 1000`
- `-104 <= target <= 104`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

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

## Dry run

Pending

## Time complexity

Pending

## Space complexity

Pending

## Edge cases

Pending

## Runtime and memory usage

Pending

_Source file: [`3sum-closest.cpp`](3sum-closest.cpp)_
