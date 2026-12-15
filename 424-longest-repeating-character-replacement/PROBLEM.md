# Intuition

Maintain a sliding window where the number of characters that need to be replaced (`window_length - maxFreq`) stays at most `k`.

# Approach

1. Use an `unordered_map<char, int>` to count character frequencies in the current window, along with `left = 0`, `maxFreq = 0`, and `maxLength = 0`.
2. Expand `right` across `s`, incrementing `mp[s[right]]` and updating `maxFreq`.
3. While `(right - left + 1) - maxFreq > k`, decrement `mp[s[left]]` and increment `left`.
4. Update `maxLength = max(maxLength, right - left + 1)` and return `maxLength`.

# Complexity

- Time complexity: $O(n)$ — Each character enters and leaves the sliding window at most once.
- Space complexity: $O(1)$ — The map stores at most 26 uppercase English letters.

# Code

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
