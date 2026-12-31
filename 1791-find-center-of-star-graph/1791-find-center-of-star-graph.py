class Solution(object):
    def findCenter(self, A):
        return next(x for x in A[0] if x in A[1])