# 7. Reverse Integer

- **Problem ID:** 7
- **Title:** Reverse Integer
- **Difficulty:** Medium
- **Topics:** Mathematics (LeetCode: Math)
- **Official LeetCode link:** [reverse-integer](https://leetcode.com/problems/reverse-integer/)

## Problem statement

Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0.



Assume the environment does not allow you to store 64-bit integers (signed or unsigned).



 


Example 1:



Input: x = 123
Output: 321



Example 2:



Input: x = -123
Output: -321



Example 3:



Input: x = 120
Output: 21



 


Constraints:




	-231 <= x <= 231 - 1

## Examples

```text
Input: x = 123
Output: 321
```

```text
Input: x = -123
Output: -321
```

```text
Input: x = 120
Output: 21
```

## Constraints

- `-231 <= x <= 231 - 1`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

```cpp
class Solution {
public:
    int reverse(int x) {

        int rev = 0;

        while (x != 0) {

            int digit = x % 10;

            x = x / 10;

            if (rev > INT_MAX / 10 ||
                (rev == INT_MAX / 10 && digit > 7)) {
                return 0;
            }

            if (rev < INT_MIN / 10 ||
                (rev == INT_MIN / 10 && digit < -8)) {
                return 0;
            }

            rev = rev * 10 + digit;
        }

        return rev;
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

_Source file: [`reverse-integer.cpp`](reverse-integer.cpp)_
