class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n=len(nums)
        map={}
        for i in range(n):
            num=nums[i]
            if num in map:
                map[num]+=1
            else:
                map[num]=1
        arr=sorted(map,key=map.get,reverse=True)
        return arr[:k]

        