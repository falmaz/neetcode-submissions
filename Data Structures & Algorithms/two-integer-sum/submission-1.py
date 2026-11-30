class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = dict()
        for i, num in enumerate(nums):
            need = target - num
            if num not in seen:
                seen[need] = i
            else:
                return [seen[num], i]