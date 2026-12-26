class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=0
        r=len(heights)-1
        maxim = 0
        while l < r :
            wid = r - l 
            currh = min(heights[l],heights[r])
            area= wid *  currh
            maxim = max(area,maxim)
            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1
        return maxim