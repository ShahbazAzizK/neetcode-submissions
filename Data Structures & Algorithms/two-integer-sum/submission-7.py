class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        track = {}
        for i in range(len(nums)):
            if target - nums[i] in track:
                second = track[target - nums[i]]
                first = i
                break
            else:
                track[nums[i]] = i
        return[second,first]
