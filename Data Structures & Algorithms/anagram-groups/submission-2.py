from collections import defaultdict, Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = {}
        for word in strs:
            sort = "".join(sorted(word))
            if sort not in grouped:
                grouped[sort] = []
            grouped[sort].append(word)
        return list(grouped.values())