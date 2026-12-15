# Intuition

Use a sliding window with a frequency array of size 128 to track required characters from `t`, expanding `right` until all characters are covered and then shrinking `left` to minimize the window.

# Approach

1. Populate `freq[128]` with character counts from `t` and set `required = t.size()`.
2. Expand `right` over `s`: if `freq[s[right]] > 0`, decrement `required`; then decrement `freq[s[right]]`.
3. While `required == 0`, update `minLen` and `start` if the current window is smaller, then increment `freq[s[left]]` (and `required` if `freq[s[left]] > 0`) and advance `left`.
4. Return `""` if `minLen == INT_MAX`, otherwise return `s.substr(start, minLen)`.

# Complexity

- Time complexity: $O(|s| + |t|)$ — Both `left` and `right` traverse `s` at most once after counting `t`.
- Space complexity: $O(1)$ — Fixed-size array of 128 ASCII integers.

# Code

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
