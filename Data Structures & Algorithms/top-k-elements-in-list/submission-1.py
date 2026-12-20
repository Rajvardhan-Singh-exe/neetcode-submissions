class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        s={}
        l=[]
        for i in range(len(nums)):
            if nums[i] in s:
                s[nums[i]]+=1
            else:
                s[nums[i]]=1
        s=sorted(s,key=s.get,reverse=True)
        return s[:k]