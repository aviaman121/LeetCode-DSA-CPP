# 2491. Smallest Even Multiple

- **Problem ID:** 2491
- **Title:** Smallest Even Multiple
- **Difficulty:** Easy
- **Topics:** Mathematics (LeetCode: Math), Number Theory
- **Official LeetCode link:** [smallest-even-multiple](https://leetcode.com/problems/smallest-even-multiple/)

## Problem statement

Given a positive integer n, return the smallest positive integer that is a multiple of both 2 and n.

## Examples

```text
Input: n = 5
Output: 10
Explanation: The smallest multiple of both 5 and 2 is 10.
```

```text
Input: n = 6
Output: 6
Explanation: The smallest multiple of both 6 and 2 is 6. Note that a number is a multiple of itself.
```

## Constraints

- `1 <= n <= 150`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

```cpp
class Solution {
public:
    int smallestEvenMultiple(int n) {
        return (n % 2 == 0) ? n : n * 2;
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

_Source file: [`smallest-even-multiple.cpp`](smallest-even-multiple.cpp)_
