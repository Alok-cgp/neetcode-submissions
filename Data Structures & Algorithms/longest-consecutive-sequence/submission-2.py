class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n=len(nums)
        longest=0
        st=set()
        for i in range(n):
            st.add(nums[i])
        for num in st:
            if num-1 not in st:
                count=1
                length=num
                while length+1 in st:
                    length+=1
                    count+=1
                longest=max(longest,count)
        return longest


        