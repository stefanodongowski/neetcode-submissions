from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_counts, t_counts = Counter(s), Counter(t)
        for char in s_counts:
            if char not in t_counts or s_counts[char] != t_counts[char]:
                return False
        for char in t_counts:
            if char not in s_counts or s_counts[char] != t_counts[char]:
                return False
        return True
