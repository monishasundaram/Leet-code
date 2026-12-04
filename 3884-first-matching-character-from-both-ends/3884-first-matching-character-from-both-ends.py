class Solution(object):
    def firstMatchingIndex(self, s):
        n = (len(s) + 1)//2

        for i in range(n):
            if s[i] == s[~i]:
                return i

        return  -1
        
