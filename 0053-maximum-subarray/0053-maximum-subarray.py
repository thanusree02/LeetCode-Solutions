class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_count = float('-inf')
        count = 0
        for num in nums:
            count += num
            if max_count < count:
                    max_count = count
            if  count < 0:
                count = 0
        
        return max_count

        