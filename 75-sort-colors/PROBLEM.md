# Intuition

Use the Dutch National Flag three-pointer algorithm to partition `0`s to the left, `1`s in the middle, and `2`s to the right in one pass.

# Approach

1. Initialize `low = 0`, `mid = 0`, and `high = nums.size() - 1`.
2. While `mid <= high`:
   - If `nums[mid] == 0`, swap `nums[low]` and `nums[mid]`, and increment both `low` and `mid`.
   - If `nums[mid] == 1`, increment `mid`.
   - If `nums[mid] == 2`, swap `nums[mid]` and `nums[high]`, and decrement `high`.

# Complexity

- Time complexity: $O(n)$ — Every step advances `mid` or decrements `high`, so each element is processed at most once.
- Space complexity: $O(1)$ — Sorts the array in place.

# Code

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
