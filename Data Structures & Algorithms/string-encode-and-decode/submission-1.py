class Solution:

    def encode(self, strs: List[str]) -> str:
        res = "".join([f"{len(s)}#{s}" for s in strs])
        return res

    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []
        l, rest = s.split("#", 1)
        res = [rest[:int(l)]]
        res.extend(self.decode(rest[int(l):]))
        return res
