class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return "#JPXfrd#Vuoto"
        if len(strs) == 1:
            return strs[0]
        separator = "#JPXfrd#"
        res = separator.join(strs)
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        if s == "#JPXfrd#Vuoto":
            return []
        if not s:
            return [s]
        ans = s.split("#JPXfrd#")
        return ans
