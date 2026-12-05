class Solution:
    def resultingString(self, s: str) -> str:
        res = []
        for ch in s:
            if res:
                d = abs(ord(res[-1]) - ord(ch))
                if d == 1 or d == 25:
                    res.pop()
                    continue
            res.append(ch)
        return "".join(res)