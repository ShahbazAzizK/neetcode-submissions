from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        test = Counter(nums)
        commons = []
        for i in range(0,k):
            commons.append(test.most_common(k)[i][0])  
        return commons      