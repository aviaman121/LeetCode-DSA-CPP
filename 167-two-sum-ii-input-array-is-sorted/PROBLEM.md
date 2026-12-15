# Intuition

Because the array is sorted, two pointers at opposite ends can narrow down the target sum: increase the sum by moving `left` right, or decrease it by moving `right` left.

# Approach

1. Initialize `left = 0` and `right = numbers.size() - 1`.
2. While `left < right`, compute `sum = numbers[left] + numbers[right]`.
3. If `sum == target`, return `{left + 1, right + 1}` (1-indexed).
4. If `sum < target`, increment `left`; otherwise, decrement `right`.

# Complexity

- Time complexity: $O(n)$ — Each pointer moves at most $n$ times across the array.
- Space complexity: $O(1)$ — Only two pointer variables are used.

# Code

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
