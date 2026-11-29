from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        chars = list(set(s) | set(t))
        s_counts, t_counts = Counter(s), Counter(t)
        for c in chars:
            if (c not in s_counts or 
                c not in t_counts or
                s_counts[c] != t_counts[c]):
                return False
        return True
            