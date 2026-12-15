# Intuition

This is equivalent to finding the longest contiguous subarray containing at most 2 distinct fruit types using a sliding window.

# Approach

1. Maintain an `unordered_map<int, int>` for fruit counts in the current window, with `left = 0` and `maxLength = 0`.
2. Expand `right` over `fruits` and increment `mp[fruits[right]]`.
3. While `mp.size() > 2`, decrement `mp[fruits[left]]`, erase it from `mp` if the count reaches `0`, and increment `left`.
4. Update `maxLength = max(maxLength, right - left + 1)` and return `maxLength`.

# Complexity

- Time complexity: $O(n)$ — Each element is added to and removed from the window at most once.
- Space complexity: $O(1)$ — The map holds at most 3 distinct fruit types at any time.

# Code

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
