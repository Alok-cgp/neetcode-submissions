class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n=len(nums)
        map={}
        for i in range(n):
            need=target-nums[i]
            if need in map:
                return [map[need],i]
            map[nums[i]]=i
        return -1
        