from collections import Counter, defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for s in strs:
            char_freq = Counter(s)
            key = "".join(sorted(char_freq.elements()))
            groups[key].append(s)
        return list(groups.values())