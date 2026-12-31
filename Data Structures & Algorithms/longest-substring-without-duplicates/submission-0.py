class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        p1, p2, max_len = 0, 0, 0
        substr = set()

        while p2 < len(s):
            while s[p2] in substr:
                substr.remove(s[p1])
                p1 += 1
            substr.add(s[p2])
            p2 += 1
            max_len = max(max_len, len(substr))
        return max_len