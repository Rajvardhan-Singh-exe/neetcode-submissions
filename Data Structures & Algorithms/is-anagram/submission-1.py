class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ds,ts={},{}
        if len(s)!=len(t):
            return False
        for i in range(len(s)):
            ds[s[i]]=ds.get(s[i],0)+1
            ts[t[i]]=ts.get(t[i],0)+1
        return ds==ts