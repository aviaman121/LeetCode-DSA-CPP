# Intuition

Treat the array values as `next` pointers in a linked list; because a duplicate exists, there must be a cycle whose entrance is the duplicate number.

# Approach

1. Initialize `slow = nums[0]` and `fast = nums[0]`.
2. Move `slow = nums[slow]` and `fast = nums[nums[fast]]` until they intersect inside the cycle.
3. Reset `slow = nums[0]` and advance both `slow = nums[slow]` and `fast = nums[fast]` one step at a time.
4. Return `slow` when they meet again.

# Complexity

- Time complexity: $O(n)$ — Floyd's cycle detection visits at most $O(n)$ indices in both phases.
- Space complexity: $O(1)$ — Uses only two integer pointers without modifying `nums`.

# Code

```cpp

class Solution {
public:
    int findDuplicate(vector<int>& nums) {

        int slow = nums[0];
        int fast = nums[0];

        // Step 1: Find intersection point
        do {
            slow = nums[slow];
            fast = nums[nums[fast]];

        } while (slow != fast);

        // Step 2: Find duplicate number
        slow = nums[0];

        while (slow != fast) {
            slow = nums[slow];
            fast = nums[fast];
        }

        return slow;
    }
};
```
