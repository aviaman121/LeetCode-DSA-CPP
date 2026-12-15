# 904. Fruit Into Baskets

- **Problem ID:** 904
- **Title:** Fruit Into Baskets
- **Difficulty:** Medium
- **Topics:** Arrays (LeetCode: Array), Hashing (LeetCode: Hash Table), Sliding Window
- **Official LeetCode link:** [fruit-into-baskets](https://leetcode.com/problems/fruit-into-baskets/)

## Problem statement

You are visiting a farm that has a single row of fruit trees arranged from left to right. The trees are represented by an integer array fruits where fruits[i] is the type of fruit the ith tree produces.



You want to collect as much fruit as possible. However, the owner has some strict rules that you must follow:




	You only have two baskets, and each basket can only hold a single type of fruit. There is no limit on the amount of fruit each basket can hold.
	Starting from any tree of your choice, you must pick exactly one fruit from every tree (including the start tree) while moving to the right. The picked fruits must fit in one of your baskets.
	Once you reach a tree with fruit that cannot fit in your baskets, you must stop.




Given the integer array fruits, return the maximum number of fruits you can pick.



 


Example 1:



Input: fruits = [1,2,1]
Output: 3
Explanation: We can pick from all 3 trees.



Example 2:



Input: fruits = [0,1,2,2]
Output: 3
Explanation: We can pick from trees [1,2,2].
If we had started at the first tree, we would only pick from trees [0,1].



Example 3:



Input: fruits = [1,2,3,2,2]
Output: 4
Explanation: We can pick from trees [2,3,2,2].
If we had started at the first tree, we would only pick from trees [1,2].



 


Constraints:




	1 <= fruits.length <= 105
	0 <= fruits[i] < fruits.length

## Examples

```text
Input: fruits = [1,2,1]
Output: 3
Explanation: We can pick from all 3 trees.
```

```text
Input: fruits = [0,1,2,2]
Output: 3
Explanation: We can pick from trees [1,2,2].
If we had started at the first tree, we would only pick from trees [0,1].
```

```text
Input: fruits = [1,2,3,2,2]
Output: 4
Explanation: We can pick from trees [2,3,2,2].
If we had started at the first tree, we would only pick from trees [1,2].
```

## Constraints

- `You only have two baskets, and each basket can only hold a single type of fruit. There is no limit on the amount of fruit each basket can hold.`
- `Starting from any tree of your choice, you must pick exactly one fruit from every tree (including the start tree) while moving to the right. The picked fruits must fit in one of your baskets.`
- `Once you reach a tree with fruit that cannot fit in your baskets, you must stop.`
- `1 <= fruits.length <= 105`
- `0 <= fruits[i] < fruits.length`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

```cpp

class Solution {
public:
    int totalFruit(vector<int>& fruits) {

        unordered_map<int, int> mp;

        int left = 0;
        int maxLength = 0;

        for (int right = 0; right < fruits.size(); right++) {

            mp[fruits[right]]++;

            while (mp.size() > 2) {
                mp[fruits[left]]--;

                if (mp[fruits[left]] == 0) {
                    mp.erase(fruits[left]);
                }

                left++;
            }

            int length = right - left + 1;
            maxLength = max(maxLength, length);
        }

        return maxLength;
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

_Source file: [`fruit-into-baskets.cpp`](fruit-into-baskets.cpp)_
