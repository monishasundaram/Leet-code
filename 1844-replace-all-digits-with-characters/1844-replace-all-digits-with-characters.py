class Solution(object):
    def replaceDigits(self, s):
        l = ""
        val = 0
        for m in s:
            if m.isalpha():
                l += m
                val = ord(m)
            else:
                l += str(chr(val+int(m)))
        return l