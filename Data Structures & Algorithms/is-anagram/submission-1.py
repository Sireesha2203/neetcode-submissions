class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1="".join(sorted(s))
        s2="".join(sorted(t))
        return True if s1==s2 else False 