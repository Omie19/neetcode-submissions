class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hs = {}
        ht = {}

        if len(s) != len(t):
            return False
        
        i = 0
        while i < len(s):
            hs[s[i]] = 1 + hs.get(s[i], 0)
            ht[t[i]] = 1 + ht.get(t[i], 0)
            i += 1
        return True if hs == ht else False
