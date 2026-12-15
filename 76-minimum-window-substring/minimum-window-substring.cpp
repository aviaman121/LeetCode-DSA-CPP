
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
