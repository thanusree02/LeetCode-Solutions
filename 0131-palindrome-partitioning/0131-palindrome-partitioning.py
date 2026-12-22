
class Solution(object):
    def partition(self, s):
        ans = []
        a = []

        def backtrack(start):
            if start == len(s):
                ans.append(a[:])
                return

            for i in range(start, len(s)):
                sub = s[start:i+1]

                if sub == sub[::-1]:
                    a.append(sub)

                    backtrack(i + 1)

                    a.pop()

        backtrack(0)

        return ans
