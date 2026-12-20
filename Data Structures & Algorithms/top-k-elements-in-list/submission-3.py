class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        s={}
        for num in nums:
            s[num] = s.get(num, 0) + 1

        sorted_keys = sorted(s, key=s.get, reverse=True)
        return sorted_keys[:k]
