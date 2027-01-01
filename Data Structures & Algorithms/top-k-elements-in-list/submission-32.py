from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        top_k = counts.most_common(k)
        commons = []

        for num, freq in top_k:
            commons.append(num)

        return commons