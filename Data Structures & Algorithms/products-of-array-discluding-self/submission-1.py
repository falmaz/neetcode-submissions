class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        pref = [1]*(l + 1)
        suff = [1]*(l + 1)
        for i in range(1, l):
            pref[i] = pref[i - 1] * nums[i - 1]
        for j in range(1, l + 1):
            suff[l - j] = suff[l - j + 1] * nums[l - j]
        res = []
        for k in range(l):
            res.append(pref[k] * suff[k + 1])
        return res