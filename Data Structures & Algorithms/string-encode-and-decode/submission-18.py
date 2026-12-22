class Solution:

    def encode(self, strs: List[str]) -> str:
        return "char(256)".join(["#"] + strs + ["#"])

    def decode(self, s: str) -> List[str]:
        return s.split("char(256)")[1:-1]
