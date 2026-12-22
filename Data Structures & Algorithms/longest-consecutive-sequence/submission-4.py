class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        arr=sorted(nums)
        longest=1
        c=1
        for i in range(1,len(arr)):
            if arr[i]==arr[i-1]+1:
                c+=1
            elif arr[i]!=arr[i-1]:
                c=1
            longest = max(longest,c)
        return longest