# 76. Minimum Window Substring

- **Problem ID:** 76
- **Title:** Minimum Window Substring
- **Difficulty:** Hard
- **Topics:** Hashing (LeetCode: Hash Table), Strings (LeetCode: String), Sliding Window
- **Official LeetCode link:** [minimum-window-substring](https://leetcode.com/problems/minimum-window-substring/)

## Problem statement

Given two strings s and t of lengths m and n respectively, return the minimum window substring of s such that every character in t (including duplicates) is included in the window. If there is no such substring, return the empty string "".



The testcases will be generated such that the answer is unique.



 


Example 1:



Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.



Example 2:



Input: s = "a", t = "a"
Output: "a"
Explanation: The entire string s is the minimum window.



Example 3:



Input: s = "a", t = "aa"
Output: ""
Explanation: Both 'a's from t must be included in the window.
Since the largest window of s only has one 'a', return empty string.



 


Constraints:




	m == s.length
	n == t.length
	1 <= m, n <= 105
	s and t consist of uppercase and lowercase English letters.




 


Follow up: Could you find an algorithm that runs in O(m + n) time?

## Examples

```text
Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
```

```text
Input: s = "a", t = "a"
Output: "a"
Explanation: The entire string s is the minimum window.
```

```text
Input: s = "a", t = "aa"
Output: ""
Explanation: Both 'a's from t must be included in the window.
Since the largest window of s only has one 'a', return empty string.
```

## Constraints

- `m == s.length`
- `n == t.length`
- `1 <= m, n <= 105`
- `s and t consist of uppercase and lowercase English letters.`

## Intuition

Pending

## Step-by-step approach

Pending

## C++ solution

```cpp

class Solution {
public:
    string minWindow(string s, string t) {

        vector<int> freq(128, 0);

        for (char c : t) {
            freq[c]++;
        }

        int left = 0;
        int start = 0;
        int minLen = INT_MAX;
        int required = t.size();

        for (int right = 0; right < s.size(); right++) {

            if (freq[s[right]] > 0) {
                required--;
            }

            freq[s[right]]--;

            while (required == 0) {

                int len = right - left + 1;

                if (len < minLen) {
                    minLen = len;
                    start = left;
                }

                freq[s[left]]++;

                if (freq[s[left]] > 0) {
                    required++;
                }

                left++;
            }
        }

        if (minLen == INT_MAX) {
            return "";
        }

        return s.substr(start, minLen);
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

_Source file: [`minimum-window-substring.cpp`](minimum-window-substring.cpp)_
