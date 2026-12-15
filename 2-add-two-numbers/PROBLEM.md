# Intuition

Simulate elementary addition digit by digit from the least significant digit (head of each list) while propagating the carry.

# Approach

1. Create a `dummyHead` node, set `tail = dummyHead`, and initialize `carry = 0`.
2. Loop while `l1 != nullptr`, `l2 != nullptr`, or `carry != 0`.
3. Sum the available node values and `carry`, create a new node with `sum % 10`, and update `carry = sum / 10`.
4. Advance `tail`, `l1`, and `l2`.
5. Save `dummyHead->next`, delete `dummyHead`, and return the result.

# Complexity

- Time complexity: $O(\max(m, n))$ — Iterates through both lists of lengths $m$ and $n$ once.
- Space complexity: $O(\max(m, n))$ — Allocates one new node per digit in the resulting sum.

# Code

```cpp
class Solution {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode* dummyHead = new ListNode(0);
        ListNode* tail = dummyHead;
        int carry = 0;

        while (l1 != nullptr || l2 != nullptr || carry != 0) {
            int digit1 = (l1 != nullptr) ? l1->val : 0;
            int digit2 = (l2 != nullptr) ? l2->val : 0;

            int sum = digit1 + digit2 + carry;

            int digit = sum % 10;
            carry = sum / 10;

            ListNode* newNode = new ListNode(digit);

            tail->next = newNode;
            tail = tail->next;

            l1 = (l1 != nullptr) ? l1->next : nullptr;
            l2 = (l2 != nullptr) ? l2->next : nullptr;
        }

        ListNode* result = dummyHead->next;

        delete dummyHead;

        return result;
    }
};
```
