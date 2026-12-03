class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        k = sorted(s)
        l = sorted(t)
        n = len(s)
        m = len(t)

        if n != m :
            return False
        else:
            for i in range(n):
                if k[i] != l[i]:
                    return False    
            return True        