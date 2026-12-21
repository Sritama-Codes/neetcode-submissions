class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups={}
        i=0
        while i < len(strs):
            word = strs[i]
            chars = sorted(word)
            key="".join(chars)
            if key not in groups:
                groups[key]=[]
            groups[key].append(word)
            i+=1
        result=[]
        for key in groups:
            result.append(groups[key])
        return result