import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Find char frequencies
        freqs = dict()
        for n in nums:
            if n in freqs:
                freqs[n] += 1
            else:
                freqs[n] = 1
        
        # Create max heap out of freqs
        heap = [(f, c) for (c, f) in freqs.items()]
        heapq.heapify_max(heap)

        # Pop off first k nodes
        res = []
        for i in range(k):
            res.append(heapq.heappop_max(heap)[1])

        return res
