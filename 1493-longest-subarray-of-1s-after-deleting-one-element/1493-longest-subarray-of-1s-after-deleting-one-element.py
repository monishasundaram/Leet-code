class Solution(object):
    def longestSubarray(self, nums):
        l = 0
        z = 0
        a = 0

        for r in range(len(nums)):
            if nums[r] == 0:
                z += 1

            while z > 1:
                if nums[l] == 0:
                    z -= 1
                l += 1

            a = max(a, r - l)

        return a