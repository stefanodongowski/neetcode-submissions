import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Find char frequencies O(n)
        freqs = dict()
        for n in nums:
            if n in freqs:
                freqs[n] += 1
            else:
                freqs[n] = 1
        
        # Create buckets based on freq < O(n)
        freq_buckets = [[] for i in range(len(nums) + 1)]
        for n, f in freqs.items():
            freq_buckets[f].append(n)

        # Get k most frequest elements
        res = []
        for i in range(len(freq_buckets)-1, 0, -1):
            for n in freq_buckets[i]:
                if len(res) == k:
                    return res
                res.append(n)
        return res
