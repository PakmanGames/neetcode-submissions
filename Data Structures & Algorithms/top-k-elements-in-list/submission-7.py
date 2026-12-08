class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencies = {} # O(n) space
        for num in nums: # O(n) time
            frequencies[num] = frequencies.get(num, 0) + 1
        
        # pairs = [(val, ke) for ke, val in frequencies.items()] # O(n) time
        # heapq.heapify_max(pairs) # O(n)

        # res = []
        # for _ in range(k): # O(k) which can be up to O(n)
        #     res.append(heapq.heappop_max(pairs)[1]) # O(logn)
        # return res

        # # Final time is O(nlogn)
        # # Final space is O(n)

        # Bucket sort attempt
        bucket = [[] for _ in range(len(nums))] # O(n) space
        for ke, val in frequencies.items(): # O(n) time
            bucket[val - 1].append(ke)
        
        res = []
        for i in range(len(bucket) - 1, -1, -1): #O(n) time
            if len(bucket[i]) > 0:
                for num in bucket[i]: # O(n) at worse case but will return so overall O(n)
                    res.append(num)
            if len(res) == k:
                return res
        return res

        '''
        amortized to O(n) since we split the work per element into buckets we dont repeat work on the same element
        the reason the overall time is O(n) is because in the bucket sorting at most we are checking over an element at once
        '''


