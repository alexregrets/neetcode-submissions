class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ks = {}
        a = []
        for x in nums:
            ks[x] = ks.get(x, 0) + 1 
        for i, v in ks.items():
            a.append(i)

       
        a.sort(key = lambda i: ks[i], reverse = True)
        a = a[:k]

        return a 
            

