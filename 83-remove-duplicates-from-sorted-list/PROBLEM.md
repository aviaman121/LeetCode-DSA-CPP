# 83. Remove Duplicates from Sorted List

- **Problem ID:** 83
- **Title:** Remove Duplicates from Sorted List
- **Difficulty:** Easy
- **Topics:** Linked Lists (LeetCode: Linked List)
- **Official LeetCode link:** [remove-duplicates-from-sorted-list](https://leetcode.com/problems/remove-duplicates-from-sorted-list/)

## Problem statement

Given the head of a sorted linked list, delete all duplicates such that each element appears only once. Return the linked list sorted as well.



 


Example 1:



Input: head = [1,1,2]
Output: [1,2]



Example 2:



Input: head = [1,1,2,3,3]
Output: [1,2,3]



 


Constraints:




	The number of nodes in the list is in the range [0, 300].
	-100 <= Node.val <= 100
	The list is guaranteed to be sorted in ascending order.

## Examples

```text
Input: head = [1,1,2]
Output: [1,2]
```

```text
Input: head = [1,1,2,3,3]
Output: [1,2,3]
```

## Constraints

- `The number of nodes in the list is in the range [0, 300].`
- `-100 <= Node.val <= 100`
- `The list is guaranteed to be sorted in ascending order.`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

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

## Dry run

Pending

## Time complexity

Pending

## Space complexity

Pending

## Edge cases

Pending

## Runtime and memory usage

Pending

_Source file: [`remove-duplicates-from-sorted-list.cpp`](remove-duplicates-from-sorted-list.cpp)_
