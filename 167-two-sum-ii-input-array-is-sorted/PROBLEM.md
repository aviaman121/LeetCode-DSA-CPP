# 167. Two Sum II - Input Array Is Sorted

- **Problem ID:** 167
- **Title:** Two Sum II - Input Array Is Sorted
- **Difficulty:** Medium
- **Topics:** Arrays (LeetCode: Array), Two Pointers, Binary Search
- **Official LeetCode link:** [two-sum-ii-input-array-is-sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)

## Problem statement

You are given a 1-indexed array of integers numbers that is already sorted in non-decreasing order.



Find two numbers such that they add up to a specific target number. Let these two numbers be numbers[index1] and numbers[index2] where 1 <= index1 < index2 <= numbers.length.



Return the indices of the two numbers index1 and index2 as an integer array [index1, index2] of length 2.



The tests are generated such that there is exactly one solution. You may not use the same element twice.



Your solution must use only constant extra space.



 


Example 1:



Input: numbers = [2,7,11,15], target = 9
Output: [1,2]
Explanation: The sum of 2 and 7 is 9. Therefore, index1 = 1, index2 = 2. We return [1, 2].



Example 2:



Input: numbers = [2,3,4], target = 6
Output: [1,3]
Explanation: The sum of 2 and 4 is 6. Therefore index1 = 1, index2 = 3. We return [1, 3].



Example 3:



Input: numbers = [-1,0], target = -1
Output: [1,2]
Explanation: The sum of -1 and 0 is -1. Therefore index1 = 1, index2 = 2. We return [1, 2].



 


Constraints:




	2 <= numbers.length <= 3 * 104
	-1000 <= numbers[i] <= 1000
	numbers is sorted in non-decreasing order.
	-1000 <= target <= 1000
	The tests are generated such that there is exactly one solution.

## Examples

```text
Input: numbers = [2,7,11,15], target = 9
Output: [1,2]
Explanation: The sum of 2 and 7 is 9. Therefore, index1 = 1, index2 = 2. We return [1, 2].
```

```text
Input: numbers = [2,3,4], target = 6
Output: [1,3]
Explanation: The sum of 2 and 4 is 6. Therefore index1 = 1, index2 = 3. We return [1, 3].
```

```text
Input: numbers = [-1,0], target = -1
Output: [1,2]
Explanation: The sum of -1 and 0 is -1. Therefore index1 = 1, index2 = 2. We return [1, 2].
```

## Constraints

- `2 <= numbers.length <= 3 * 104`
- `-1000 <= numbers[i] <= 1000`
- `numbers is sorted in non-decreasing order.`
- `-1000 <= target <= 1000`
- `The tests are generated such that there is exactly one solution.`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int left = 0;
        int right = numbers.size() - 1;

        while (left < right) {
            int sum = numbers[left] + numbers[right];

            if (sum == target) {
                return {left + 1, right + 1};
            }
            else if (sum < target) {
                left++;
            }
            else {
                right--;
            }
        }

        return {};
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

_Source file: [`two-sum-ii-input-array-is-sorted.cpp`](two-sum-ii-input-array-is-sorted.cpp)_
