from collections import Counter, defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_groups = defaultdict(list)
        for s in strs:
            string_hash = self.create_hash(s)
            anagram_groups[string_hash].append(s)
        return list(anagram_groups.values())
    
    def create_hash(self, s: str) -> str:
        s_counts = [0] * 26
        for c in s:
            i = ord(c) - ord("a")
            s_counts[i] += 1
        return tuple(s_counts)