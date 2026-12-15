# 1281. Subtract the Product and Sum of Digits of an Integer

- **Problem ID:** 1281
- **Title:** Subtract the Product and Sum of Digits of an Integer
- **Difficulty:** Easy
- **Topics:** Mathematics (LeetCode: Math)
- **Official LeetCode link:** [subtract-the-product-and-sum-of-digits-of-an-integer](https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/)

## Problem statement

Given an integer number n, return the difference between the product of its digits and the sum of its digits.

## Examples

```text
Input: n = 234
Output: 15
Explanation:
Product of digits = 2 * 3 * 4 = 24
Sum of digits = 2 + 3 + 4 = 9
Result = 24 - 9 = 15
```

```text
Input: n = 4421
Output: 21
Explanation:
Product of digits = 4 * 4 * 2 * 1 = 32
Sum of digits = 4 + 4 + 2 + 1 = 11
Result = 32 - 11 = 21
```

## Constraints

- `1 <= n <= 10^5`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

```cpp
class Solution {
public:
    int subtractProductAndSum(int n) {
        int product = 1, sum = 0;

        while (n > 0) {
            int digit = n % 10;
            product *= digit;
            sum += digit;
            n /= 10;
        }

        return product - sum;
    }
};
```

## Dry run

Pending

## Time complexity

Pending

## Space complexity

Pending

## Runtime and memory usage

Runtime: 0 ms (100.00%)
Memory: 8 MB (9.10%)

_Source file: [`subtract-the-product-and-sum-of-digits-of-an-integer.cpp`](subtract-the-product-and-sum-of-digits-of-an-integer.cpp)_
