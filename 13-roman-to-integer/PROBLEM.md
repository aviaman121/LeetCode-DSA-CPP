# Intuition

Roman numerals normally add from left to right, except when a smaller value precedes a larger value, in which case it is subtracted.

# Approach

1. Store the integer value of each Roman symbol in an `unordered_map<char, int>`.
2. Iterate through the string `s` from left to right.
3. If `i + 1 < s.length()` and `mp[s[i]] < mp[s[i + 1]]`, subtract `mp[s[i]]` from `ans`; otherwise, add `mp[s[i]]`.
4. Return `ans`.

# Complexity

- Time complexity: $O(n)$ — We iterate through the string of length $n$ once, with $O(1)$ map lookups.
- Space complexity: $O(1)$ — The map holds a fixed set of 7 Roman numeral symbols.

# Code

```cpp
class Solution {
public:
    int romanToInt(string s) {

        unordered_map<char, int> mp;

        mp['I'] = 1;
        mp['V'] = 5;
        mp['X'] = 10;
        mp['L'] = 50;
        mp['C'] = 100;
        mp['D'] = 500;
        mp['M'] = 1000;

        int ans = 0;

        for (int i = 0; i < s.length(); i++) {

            if (i + 1 < s.length() && mp[s[i]] < mp[s[i + 1]]) {
                ans -= mp[s[i]];
            }
            else {
                ans += mp[s[i]];
            }
        }

        return ans;
    }
};
```
