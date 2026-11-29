class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#" and j < len(s):
                j += 1
            word_len = int(s[i:j])
            i = j + 1
            res.append(s[i:i+word_len])
            i += word_len
        return res
