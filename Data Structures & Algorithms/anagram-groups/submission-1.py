class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lists = {}

        for anagram in strs:
            sorted_str = "".join(sorted(anagram))
            if sorted_str in lists:
                lists[sorted_str].append(anagram)
            else:
                lists[sorted_str] = [anagram]

        return list(lists.values())