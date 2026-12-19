class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0, len(heights)-1
        res = 0

        if not heights: return 0 

        while l < r:
            length = r-l
            if heights[l]<heights[r]:
                area = length * heights[l]
                res = max(res, area)
                l += 1
            else:
                area = length * heights[r]
                res = max(res, area) 
                r-=1

        return res
