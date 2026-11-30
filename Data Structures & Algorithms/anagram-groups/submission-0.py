class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        keys = [tuple(sorted(s)) for s in strs]
        groups = defaultdict(list)
        for i, s in enumerate(strs):
            groups[keys[i]].append(s)
        return list(groups.values())