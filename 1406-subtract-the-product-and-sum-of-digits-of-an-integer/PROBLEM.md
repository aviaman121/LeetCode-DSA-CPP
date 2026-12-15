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

> **AI-generated explanation based on the submitted C++ solution.**

Process each decimal digit once and update both the product and sum as it is extracted. This avoids converting the number to a string or storing its digits.

## Step-by-step approach

1. Initialize the digit product to `1` and the digit sum to `0`.
2. While `n` is positive, get its last digit with `n % 10`.
3. Multiply the product by that digit and add it to the sum.
4. Remove the processed digit with integer division, `n /= 10`.
5. Return the product minus the sum.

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

For `n = 234`:

| `n` before | Digit (`n % 10`) | Product after | Sum after | `n` after (`n / 10`) |
|---:|---:|---:|---:|---:|
| 234 | 4 | 4 | 4 | 23 |
| 23 | 3 | 12 | 7 | 2 |
| 2 | 2 | 24 | 9 | 0 |

The method returns `24 - 9 = 15`.

## Time complexity

`O(d)`, where `d` is the number of digits in `n` (equivalently `O(log n)`).

## Space complexity

`O(1)` auxiliary space; only a fixed number of integer variables are used.

## Edge cases

- A one-digit input has identical product and sum, so the result is `0` (for example, `n = 7`).
- If any digit is zero, the product becomes `0`; for example, `n = 105` gives `0 - 6 = -6`.
- The constraints require `n >= 1`, so the loop always processes at least one digit and the product's initial value of `1` is replaced by the first digit.

## Runtime and memory usage

Runtime: 0 ms (100.00%)
Memory: 8 MB (9.10%)

_Source file: [`subtract-the-product-and-sum-of-digits-of-an-integer.cpp`](subtract-the-product-and-sum-of-digits-of-an-integer.cpp)_
