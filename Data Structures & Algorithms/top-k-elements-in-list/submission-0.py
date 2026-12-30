class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        frequency = [[] for _ in range(len(nums)+ 1)]

        for num in nums:
            if num in count:
                count[num] = count[num] + 1
            else:
                count[num] = 1

        for num, freq in count.items():
            frequency[freq].append(num)

        result = []
        for i in range(len(frequency) - 1, 0, -1):
            for num in frequency[i]:
                result.append(num)
                if len(result) == k:
                    return result