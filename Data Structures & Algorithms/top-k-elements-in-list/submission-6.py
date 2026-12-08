class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencies = {} # O(n) space
        for num in nums: # O(n) time
            frequencies[num] = frequencies.get(num, 0) + 1
        
        pairs = [(val, ke) for ke, val in frequencies.items()] # O(n) time
        heapq.heapify_max(pairs) # O(n)

        res = []
        for _ in range(k): # O(k) which can be up to O(n)
            res.append(heapq.heappop_max(pairs)[1]) # O(logn)
        return res

        # Final time is O(nlogn)
        # Final space is O(n)