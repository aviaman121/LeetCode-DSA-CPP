# Intuition

Use Floyd's Cycle Detection (tortoise and hare) to detect if a cycle exists, then reset one pointer to `head` and advance both at speed 1 to find the cycle's entry node.

# Approach

1. Initialize `slow = head` and `fast = head`.
2. Move `slow` by 1 step and `fast` by 2 steps until they meet (cycle found) or `fast` reaches `nullptr` (no cycle).
3. If no cycle is found, return `NULL`.
4. Reset `slow = head`, then move both `slow` and `fast` by 1 step at a time until they meet again; return `slow`.

# Complexity

- Time complexity: $O(n)$ — Both phases traverse at most a linear number of nodes.
- Space complexity: $O(1)$ — Only two pointers and a boolean flag are used.

# Code

```cpp
class Solution {
public:
    ListNode *detectCycle(ListNode *head) {
        ListNode* slow=head;
        ListNode* fast=head;
        bool isCycle=false;

        while(fast != nullptr && fast->next != nullptr){
            slow=slow->next;
            fast=fast->next->next;

            if(slow == fast){
                isCycle=true;
                break;
            }
        }
        if(!isCycle) return NULL;

        slow=head;

        while(slow != fast){
            slow = slow->next;
            fast = fast->next;
        }

        return slow;

        
    }
};
```
