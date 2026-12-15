# Intuition

Repeatedly summing the squares of digits either reaches `1` or enters a cycle. Floyd's slow/fast pointer technique detects the cycle without extra memory.

# Approach

1. Define `getNext(n)` to compute the sum of the squares of `n`'s digits.
2. Initialize `slow = n` and `fast = n`.
3. In a `do-while` loop, advance `slow = getNext(slow)` and `fast = getNext(getNext(fast))` until `slow == fast`.
4. Return `slow == 1`.

# Complexity

- Time complexity: $O(\log n)$ — Computing the next number takes $O(\log n)$ time, and values quickly fall into a bounded cycle.
- Space complexity: $O(1)$ — No hash set is needed; only `slow` and `fast` pointers are stored.

# Code

```cpp
class Solution {
public:

    int getNext(int n) {

        int sum = 0;

        while (n > 0) {

            int digit = n % 10;

            sum = sum + digit * digit;

            n = n / 10;
        }

        return sum;
    }

    bool isHappy(int n) {

        int slow = n;
        int fast = n;

        do {

            slow = getNext(slow);

            fast = getNext(getNext(fast));

        } while (slow != fast);

        return slow == 1;
    }
};
```
