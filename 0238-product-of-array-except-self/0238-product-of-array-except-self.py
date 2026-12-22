class Solution(object):
    def productExceptSelf(self, nums):
        n = len(nums)
        b = [1] * n

        prefix = 1

        for i in range(n):
            b[i] = prefix
            prefix *= nums[i]

        suffix = 1

        for i in range(n-1, -1, -1):
            b[i] *= suffix
            suffix *= nums[i]

        return b
