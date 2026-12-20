class Solution(object):
    def twoSum(self, nums, target):
        a = {}

        for i in range(len(nums)):
            rem = target - nums[i]

            if rem in a:
                return [a[rem], i]

            a[nums[i]] = i