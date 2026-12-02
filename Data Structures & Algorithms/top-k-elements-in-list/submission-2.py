import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        return [n[1] for n in heapq.nlargest(k, [(count, num) for num, count in counts.items()])]