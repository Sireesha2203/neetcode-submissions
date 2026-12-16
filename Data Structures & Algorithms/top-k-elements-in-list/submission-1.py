class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for n in nums:
            if n in d :
                d[n]+=1 
            else:
                d[n]=1 
        d=sorted(d, key=d.get, reverse=True)
        return d[:k]
