# 287. Find the Duplicate Number

- **Problem ID:** 287
- **Title:** Find the Duplicate Number
- **Difficulty:** Medium
- **Topics:** Arrays (LeetCode: Array), Two Pointers, Binary Search, Bit Manipulation, Pigeonhole Principle, Floyd's Cycle Finding Algorithm
- **Official LeetCode link:** [find-the-duplicate-number](https://leetcode.com/problems/find-the-duplicate-number/)

## Problem statement

Given an array of integers nums containing n + 1 integers where each integer is in the range [1, n] inclusive.



There is only one repeated number in nums, return this repeated number.



You must solve the problem without modifying the array nums and using only constant extra space.



 


Example 1:



Input: nums = [1,3,4,2,2]
Output: 2



Example 2:



Input: nums = [3,1,3,4,2]
Output: 3



Example 3:



Input: nums = [3,3,3,3,3]
Output: 3


 


Constraints:




	1 <= n <= 105
	nums.length == n + 1
	1 <= nums[i] <= n
	All the integers in nums appear only once except for precisely one integer which appears two or more times.




 


Follow up:




	How can we prove that at least one duplicate number must exist in nums?
	Can you solve the problem in linear runtime complexity?

## Examples

```text
Input: nums = [1,3,4,2,2]
Output: 2
```

```text
Input: nums = [3,1,3,4,2]
Output: 3
```

```text
Input: nums = [3,3,3,3,3]
Output: 3
```

## Constraints

- `1 <= n <= 105`
- `nums.length == n + 1`
- `1 <= nums[i] <= n`
- `All the integers in nums appear only once except for precisely one integer which appears two or more times.`
- `How can we prove that at least one duplicate number must exist in nums?`
- `Can you solve the problem in linear runtime complexity?`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

```cpp

class Solution {
public:
    int findDuplicate(vector<int>& nums) {

        int slow = nums[0];
        int fast = nums[0];

        // Step 1: Find intersection point
        do {
            slow = nums[slow];
            fast = nums[nums[fast]];

        } while (slow != fast);

        // Step 2: Find duplicate number
        slow = nums[0];

        while (slow != fast) {
            slow = nums[slow];
            fast = nums[fast];
        }

        return slow;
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

_Source file: [`find-the-duplicate-number.cpp`](find-the-duplicate-number.cpp)_
