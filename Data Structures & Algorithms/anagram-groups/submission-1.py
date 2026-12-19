class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final=[]
        temp=[]
        strs=sorted(strs,key=sorted)
        tem=strs[0]
        for i in strs:
            if sorted(i)==sorted(tem):
                temp.append(i)
            else:
                final.append(temp)
                temp=[]
                temp.append(i)
                tem=i
        final.append(temp)
        return final