class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)
        for i in strs:
            k = tuple(sorted(i))
            group[k].append(i)
        return list(group.values())
 





