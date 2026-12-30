class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        differences = {}

        for idx, num in enumerate(nums):
            difference = target - num

            if difference in differences:
                return [differences[difference], idx]
            
            differences[num] = idx