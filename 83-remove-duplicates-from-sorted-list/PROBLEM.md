# Intuition

Since the linked list is sorted, any duplicate values are adjacent and can be skipped by relinking `i->next`.

# Approach

1. Start pointer `i` at `head`.
2. While `i != nullptr && i->next != nullptr`:
   - If `i->val == i->next->val`, bypass the duplicate with `i->next = i->next->next`.
   - Otherwise, advance `i = i->next`.
3. Return `head`.

# Complexity

- Time complexity: $O(n)$ — Traverses each node in the list once.
- Space complexity: $O(1)$ — Modifies pointers in place.

# Code

```cpp

class Solution {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        ListNode* i = head;

        while (i != nullptr && i->next != nullptr) {
            if (i->val == i->next->val) {
                i->next = i->next->next;
            } else {
                i = i->next;
            }
        }

        return head;
    }
};
```
