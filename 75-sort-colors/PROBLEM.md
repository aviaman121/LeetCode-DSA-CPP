# 75. Sort Colors

- **Problem ID:** 75
- **Title:** Sort Colors
- **Difficulty:** Medium
- **Topics:** Arrays (LeetCode: Array), Two Pointers, Sorting, Quicksort, Bubble Sort
- **Official LeetCode link:** [sort-colors](https://leetcode.com/problems/sort-colors/)

## Problem statement

You are given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.



We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.



You must solve this problem without using the library's sort function.



 


Example 1:





Input: nums = [2,0,2,1,1,0]



Output: [0,0,1,1,2,2]



Explanation:



The array has two 0s, two 1s, and two 2s. Sorting them in-place places all 0s first, then all 1s, then all 2s.





Example 2:





Input: nums = [2,0,1]



Output: [0,1,2]



Explanation:



The array has one each of 0, 1, and 2, arranged in-place in the order 0, 1, 2.





 


Constraints:




	n == nums.length
	1 <= n <= 300
	nums[i] is either 0, 1, or 2.




 


Follow up: Could you come up with a one-pass algorithm using only constant extra space?

## Examples

Pending

## Constraints

- `n == nums.length`
- `1 <= n <= 300`
- `nums[i] is either 0, 1, or 2.`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

```cpp
class Solution {
public:
    void sortColors(vector<int>& nums) {
        int low = 0;
        int mid = 0;
        int high = nums.size() - 1;

        while (mid <= high) {
            if (nums[mid] == 0) {
                swap(nums[low], nums[mid]);
                low++;
                mid++;
            }
            else if (nums[mid] == 1) {
                mid++;
            }
            else {
                swap(nums[mid], nums[high]);
                high--;
            }
        }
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

_Source file: [`sort-colors.cpp`](sort-colors.cpp)_
