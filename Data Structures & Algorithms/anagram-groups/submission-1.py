class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        a = {}
        
        for x in strs:
            if ''.join(sorted(x)) in a:
                a[''.join(sorted(x))].append(x)
            else:
                a[''.join(sorted(x))] = []
                a[''.join(sorted(x))].append(x)
        b = []
        for v in a.values():
            b.append(v)
        return b 
        
            
        