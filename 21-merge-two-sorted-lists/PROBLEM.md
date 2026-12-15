# Intuition

Use a dummy head node and compare the current nodes of both sorted lists, attaching the smaller node to the merged tail.

# Approach

1. Create a stack-allocated `dummy(0)` node and set `tail = &dummy`.
2. While both `list1` and `list2` are non-null, attach the smaller node to `tail->next`, advance that list pointer, and advance `tail`.
3. Attach any remaining nodes from whichever list is non-null.
4. Return `dummy.next`.

# Complexity

- Time complexity: $O(m + n)$ — Each node in `list1` (length $m$) and `list2` (length $n$) is visited once.
- Space complexity: $O(1)$ — Nodes are relinked in place using a single stack-allocated dummy node.

# Code

```cpp

class Solution {
public:
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {

        ListNode dummy(0);
        ListNode* tail = &dummy;

        while (list1 != nullptr && list2 != nullptr) {

            if (list1->val <= list2->val) {

                tail->next = list1;
                list1 = list1->next;

            } else {

                tail->next = list2;
                list2 = list2->next;
            }

            tail = tail->next;
        }

        if (list1 != nullptr) {
            tail->next = list1;
        } else {
            tail->next = list2;
        }

        return dummy.next;
    }
};
```
