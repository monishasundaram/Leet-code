class Solution(object):
    def minDeletion(self, s, k):
        counts = sorted(Counter(s).values(), reverse=True)
        return sum(counts[k:])