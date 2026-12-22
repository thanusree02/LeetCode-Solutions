class Solution(object):
    def pivotArray(self, nums, pivot):
        """
        :type nums: List[int]
        :type pivot: int
        :rtype: List[int]
        """
        n = pivot
        a=[]
        b = []
        for i in nums:
            if i < n:
                a.append(i)
            if i > n :
                b.append(i)
            if i == n:
                b.insert(0,i)
        a = a[:]+b[:]
        return a


            
        