class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = {}
        n = len(nums)

        for num in nums:
            if not num in count:
                count[num] = 1
            else:
                count[num] += 1

        for i,j in count.items():
            if count[i]>=n/2:
                return i
            else:
                continue