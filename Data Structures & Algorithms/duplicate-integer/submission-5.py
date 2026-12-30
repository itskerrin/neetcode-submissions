class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new_list = set()

        new_list.update(nums)

        if len(new_list) < len(nums):
            return True
        else:
            return False