class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = dict()
        for n in nums:
            if n in freqs:
                freqs[n] += 1
            else:
                freqs[n] = 1
        pairs = list(freqs.items())
        pairs.sort(reverse=True, key=lambda pair: pair[1])
        return [pair[0] for pair in pairs[0:k]]
