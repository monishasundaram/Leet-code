# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        left, right = 1, n
        first_bad = n
        
        while left <= right:
            mid = (left + right) // 2
            
            if isBadVersion(mid):
                first_bad = mid
                right = mid - 1  # Check left for earlier bad
            else:
                left = mid + 1   # Search right
        
        return first_bad
        