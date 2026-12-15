# 424. Longest Repeating Character Replacement

- **Problem ID:** 424
- **Title:** Longest Repeating Character Replacement
- **Difficulty:** Medium
- **Topics:** Hashing (LeetCode: Hash Table), Strings (LeetCode: String), Sliding Window
- **Official LeetCode link:** [longest-repeating-character-replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)

## Problem statement

You are given a string s and an integer k. You can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most k times.



Return the length of the longest substring containing the same letter you can get after performing the above operations.



 


Example 1:



Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.



Example 2:



Input: s = "AABABBA", k = 1
Output: 4
Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
The substring "BBBB" has the longest repeating letters, which is 4.
There may exists other ways to achieve this answer too.


 


Constraints:




	1 <= s.length <= 105
	s consists of only uppercase English letters.
	0 <= k <= s.length

## Examples

```text
Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.
```

```text
Input: s = "AABABBA", k = 1
Output: 4
Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
The substring "BBBB" has the longest repeating letters, which is 4.
There may exists other ways to achieve this answer too.
```

## Constraints

- `1 <= s.length <= 105`
- `s consists of only uppercase English letters.`
- `0 <= k <= s.length`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

```cpp

class Solution {
public:
    int characterReplacement(string s, int k) {

        unordered_map<char, int> mp;

        int left = 0;
        int maxLength = 0;
        int maxFreq = 0;

        for (int right = 0; right < s.size(); right++) {

            mp[s[right]]++;

            maxFreq = max(maxFreq, mp[s[right]]);

            while ((right - left + 1) - maxFreq > k) {

                mp[s[left]]--;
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

_Source file: [`longest-repeating-character-replacement.cpp`](longest-repeating-character-replacement.cpp)_
