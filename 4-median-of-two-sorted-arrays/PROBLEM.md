# Intuition

Binary search the partition index on the smaller array so that the combined left half and right half are balanced and every element on the left is less than or equal to every element on the right.

# Approach

1. Ensure `nums1` is the smaller array by swapping if `nums1.size() > nums2.size()`.
2. Binary search `cut1` in `[0, m]` and set `cut2 = (m + n + 1) / 2 - cut1`.
3. Compute boundary values `l1, l2, r1, r2` using `INT_MIN` / `INT_MAX` for out-of-bounds cuts.
4. If `l1 <= r2 && l2 <= r1`, return `(max(l1, l2) + min(r1, r2)) / 2.0` when `m + n` is even, or `max(l1, l2)` when odd.
5. Otherwise adjust `right = cut1 - 1` if `l1 > r2`, or `left = cut1 + 1`.

# Complexity

- Time complexity: $O(\log(\min(m, n)))$ — Binary search runs only on the smaller array.
- Space complexity: $O(1)$ — Only index and boundary variables are used.

# Code

```cpp

class Solution {
public:
    double findMedianSortedArrays(vector<int>& nums1, vector<int>& nums2) {

        // Binary search hamesha smaller array par karenge
        if (nums1.size() > nums2.size()) {
            return findMedianSortedArrays(nums2, nums1);
        }

        int m = nums1.size();
        int n = nums2.size();

        int left = 0;
        int right = m;

        while (left <= right) {

            int cut1 = (left + right) / 2;
            int cut2 = (m + n + 1) / 2 - cut1;

            int l1 = (cut1 == 0) ? INT_MIN : nums1[cut1 - 1];
            int l2 = (cut2 == 0) ? INT_MIN : nums2[cut2 - 1];

            int r1 = (cut1 == m) ? INT_MAX : nums1[cut1];
            int r2 = (cut2 == n) ? INT_MAX : nums2[cut2];

            if (l1 <= r2 && l2 <= r1) {

                if ((m + n) % 2 == 0) {
                    return (max(l1, l2) + (double)min(r1, r2)) / 2.0;
                }
                else {
                    return max(l1, l2);
                }
            }

            else if (l1 > r2) {
                right = cut1 - 1;
            }

            else {
                left = cut1 + 1;
            }
        }

        return 0.0;
    }
};
```
