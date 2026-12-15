# Intuition

Apply the standard Celsius-to-Kelvin and Celsius-to-Fahrenheit conversion formulas directly.

# Approach

1. Compute Kelvin as `celsius + 273.15`.
2. Compute Fahrenheit as `celsius * 1.80 + 32.00`.
3. Return both values in a `vector<double>`.

# Complexity

- Time complexity: $O(1)$ — Constant-time arithmetic operations.
- Space complexity: $O(1)$ — Returns a fixed-size 2-element vector.

# Code

```cpp
class Solution {
public:
    vector<double> convertTemperature(double celsius) {
        return {celsius + 273.15, celsius * 1.80 + 32.00};
    }
};
```
