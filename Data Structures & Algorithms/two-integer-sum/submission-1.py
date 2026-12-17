
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # two sum -> dict (hash map)
        # dict[diff] = idx
        # if nums in dict -> return dict[nums], idx of nums
        d = {}

        for i, v in enumerate(nums):
            if v in d:
                return [d[v], i]

            d[target-v] = i
