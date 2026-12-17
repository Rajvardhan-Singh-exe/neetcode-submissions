class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            find=target-nums[i]
            for k in range(len(nums)):
                if i!=k:
                    if nums[k]==find :
                        return [i,k]