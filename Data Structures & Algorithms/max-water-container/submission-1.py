class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        left=0
        right=n-1
        maxWater=0
        while left<right:
            w=right-left
            area=w*min(heights[left],heights[right])
            maxWater=max(maxWater,area)
            if heights[left]<heights[right]:
                left+=1
            else:
                right-=1
                
        return maxWater
    
        