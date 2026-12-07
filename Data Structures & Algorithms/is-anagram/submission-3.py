class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashS = {}
        hashT = {}

        for c in s:
            if c in hashS:
                hashS[c] += 1
            else:
                hashS[c] = 1
        
        for c in t:
            if c in hashT:
                hashT[c] += 1
            else:
                hashT[c] = 1
        
        if hashS == hashT:
            return True
        else:
            return False