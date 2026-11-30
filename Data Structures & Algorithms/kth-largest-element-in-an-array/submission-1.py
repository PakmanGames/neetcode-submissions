class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify_max(nums) # O(nlogn) t
        res = None
        for _ in range(k):
            res = heapq.heappop_max(nums) # O(logn) t
        
        return res
        # O(1) space