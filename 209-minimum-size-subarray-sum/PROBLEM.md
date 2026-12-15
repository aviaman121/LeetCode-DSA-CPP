# 209. Minimum Size Subarray Sum

- **Problem ID:** 209
- **Title:** Minimum Size Subarray Sum
- **Difficulty:** Medium
- **Topics:** Arrays (LeetCode: Array), Binary Search, Sliding Window, Prefix Sum
- **Official LeetCode link:** [minimum-size-subarray-sum](https://leetcode.com/problems/minimum-size-subarray-sum/)

## Problem statement

Given an array of positive integers nums and a positive integer target, return the minimal length of a subarray whose sum is greater than or equal to target. If there is no such subarray, return 0 instead.



 


Example 1:



Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the problem constraint.



Example 2:



Input: target = 4, nums = [1,4,4]
Output: 1



Example 3:



Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0



 


Constraints:




	1 <= target <= 109
	1 <= nums.length <= 105
	1 <= nums[i] <= 104




 

Follow up: If you have figured out the O(n) solution, try coding another solution of which the time complexity is O(n log(n)).

## Examples

```text
Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the problem constraint.
```

```text
Input: target = 4, nums = [1,4,4]
Output: 1
```

```text
Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0
```

## Constraints

- `1 <= target <= 109`
- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 104`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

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

_Source file: [`minimum-size-subarray-sum.cpp`](minimum-size-subarray-sum.cpp)_
