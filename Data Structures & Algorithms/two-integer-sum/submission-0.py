class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a = target
        for i in nums :
            a = a - i
            if (a in nums):
                return [nums.index(i),nums.index(a)]
            else:
                a = target