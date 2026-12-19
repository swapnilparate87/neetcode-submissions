class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        tar = {}

        for i in range(len(nums)):
            a = target - nums[i]
            if a in tar:
                j = tar[a]
                return [j,i]

            else:
                tar[nums[i]]=i

        return False