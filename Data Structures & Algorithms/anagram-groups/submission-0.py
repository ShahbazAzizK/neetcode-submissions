class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        allgrp = {}
        for word in strs:
            wk = "".join(sorted(word))
            if wk not in allgrp:
                allgrp[wk] = []
            allgrp[wk].append(word)
        return list(allgrp.values())