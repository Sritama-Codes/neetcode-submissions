class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        i=0
        while(i<len(nums)):
            num=nums[i]
            complement=target-num
            if complement in seen:
                return [seen[complement],i]
            seen[num]=i
            i=i+1
        return []
    