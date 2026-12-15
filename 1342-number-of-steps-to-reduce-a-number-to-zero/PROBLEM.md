# Intuition

Simulate the reduction process directly: if the number is even, halve it; if it is odd, subtract 1 to make it even.

# Approach

1. Initialize `count = 0`.
2. While `num > 0`, divide `num` by `2` if `num % 2 == 0`, otherwise subtract `1`.
3. Increment `count` after each operation and return `count`.

# Complexity

- Time complexity: $O(\log n)$ — Each odd step is followed by an even step that halves `num`, so `num` shrinks logarithmically.
- Space complexity: $O(1)$ — Only a single counter variable is used.

# Code

```cpp

class Solution {
public:
    int numberOfSteps(int num) {
        int count = 0;

        while (num > 0) {
            if (num % 2 == 0) {
                num = num / 2;
            }
            else {
                num = num - 1;
            }

            count++;
        }

        return count;
    }
};
```
