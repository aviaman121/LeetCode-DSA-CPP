# 21. Merge Two Sorted Lists

- **Problem ID:** 21
- **Title:** Merge Two Sorted Lists
- **Difficulty:** Easy
- **Topics:** Linked Lists (LeetCode: Linked List), Recursion
- **Official LeetCode link:** [merge-two-sorted-lists](https://leetcode.com/problems/merge-two-sorted-lists/)

## Problem statement

You are given the heads of two sorted linked lists list1 and list2.



Merge the two lists into one sorted list. The merged list must contain all the original nodes, with their links rearranged so that the values are in non-decreasing order.



Return the head of the merged linked list.



 


Example 1:



Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]



Example 2:



Input: list1 = [], list2 = []
Output: []



Example 3:



Input: list1 = [], list2 = [0]
Output: [0]



 


Constraints:




	The number of nodes in both lists is in the range [0, 50].
	-100 <= Node.val <= 100
	Both list1 and list2 are sorted in non-decreasing order.

## Examples

```text
Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]
```

```text
Input: list1 = [], list2 = []
Output: []
```

```text
Input: list1 = [], list2 = [0]
Output: [0]
```

## Constraints

- `The number of nodes in both lists is in the range [0, 50].`
- `-100 <= Node.val <= 100`
- `Both list1 and list2 are sorted in non-decreasing order.`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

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

_Source file: [`merge-two-sorted-lists.cpp`](merge-two-sorted-lists.cpp)_
