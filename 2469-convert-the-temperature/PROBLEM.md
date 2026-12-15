# 2556. Convert the Temperature

- **Problem ID:** 2556
- **Title:** Convert the Temperature
- **Difficulty:** Easy
- **Topics:** Mathematics (LeetCode: Math)
- **Official LeetCode link:** [convert-the-temperature](https://leetcode.com/problems/convert-the-temperature/)

## Problem statement

You are given a non-negative floating point number rounded to two decimal places celsius, that denotes the temperature in Celsius.



You should convert Celsius into Kelvin and Fahrenheit and return it as an array ans = [kelvin, fahrenheit].



Return the array ans. Answers within 10-5 of the actual answer will be accepted.



Note that:




	Kelvin = Celsius + 273.15
	Fahrenheit = Celsius * 1.80 + 32.00




 


Example 1:



Input: celsius = 36.50
Output: [309.65000,97.70000]
Explanation: Temperature at 36.50 Celsius converted in Kelvin is 309.65 and converted in Fahrenheit is 97.70.



Example 2:



Input: celsius = 122.11
Output: [395.26000,251.79800]
Explanation: Temperature at 122.11 Celsius converted in Kelvin is 395.26 and converted in Fahrenheit is 251.798.



 


Constraints:




	0 <= celsius <= 1000

## Examples

```text
Input: celsius = 36.50
Output: [309.65000,97.70000]
Explanation: Temperature at 36.50 Celsius converted in Kelvin is 309.65 and converted in Fahrenheit is 97.70.
```

```text
Input: celsius = 122.11
Output: [395.26000,251.79800]
Explanation: Temperature at 122.11 Celsius converted in Kelvin is 395.26 and converted in Fahrenheit is 251.798.
```

## Constraints

- `Kelvin = Celsius + 273.15`
- `Fahrenheit = Celsius * 1.80 + 32.00`
- `0 <= celsius <= 1000`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

```cpp
class Solution {
public:
    vector<double> convertTemperature(double celsius) {
        return {celsius + 273.15, celsius * 1.80 + 32.00};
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

_Source file: [`convert-the-temperature.cpp`](convert-the-temperature.cpp)_
