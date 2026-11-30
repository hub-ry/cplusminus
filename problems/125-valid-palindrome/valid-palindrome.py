class Solution:
    def isPalindrome(self, s: str) -> bool:
        sr = []
        for c in s: 
            if c.isalnum():
                c = c.lower()
                sr.append(c)
        
        r = len(sr) - 1
        l = 0

        while (l <= r):
            if sr[l] != sr[r]:
                return False
            l+= 1
            r -= 1
        return True