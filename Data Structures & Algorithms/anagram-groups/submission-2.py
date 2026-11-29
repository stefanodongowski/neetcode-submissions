from collections import Counter, defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_groups = defaultdict(list)
        for s in strs:
            string_hash = self.create_hash(s)
            anagram_groups[string_hash].append(s)
        return list(anagram_groups.values())
    
    def create_hash(self, s: str) -> str:
        s_counts = sorted(list(Counter(s).items()))
        s_hash = ""
        for count in s_counts:
            s_hash += count[0] + str(count[1])
        return s_hash