class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    #     firstMap, secondMap = {}, {}
    #     if len(s) != len(t):
    #         return False

    #     for i in range(len(s)):
    #         firstMap[s[i]] = 1 + firstMap.get(s[i], 0)
    #         secondMap[t[i]] = 1 + secondMap.get(t[i], 0)

    #     for char in firstMap:
    #         if firstMap[char] != secondMap.get(char, 0):
    #             return False

    #     return True

        return True if sorted(s) == sorted(t) else False