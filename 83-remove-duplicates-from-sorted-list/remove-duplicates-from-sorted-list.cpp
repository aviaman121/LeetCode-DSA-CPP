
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
