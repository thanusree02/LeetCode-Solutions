class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        a = []
        def binary_string(string):
            if len(string) == len(nums):
                a.append(string[:])
                return
            for i in nums:
                if i not in string:
                    string.append(i)
                    binary_string(string)
                    string.pop()
        binary_string([])
        return a

        