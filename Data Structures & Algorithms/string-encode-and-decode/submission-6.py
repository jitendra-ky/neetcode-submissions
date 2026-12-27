class Solution:

    def encode(self, strs: List[str]) -> str:
        header = [chr(len(s)) for s in strs]
        header += [chr(100)] * (100 - len(header)) # make sure header is of len 100
        code = "".join(header) + "".join(strs)
        return code

    def decode(self, s: str) -> List[str]:
        header = s[:100]
        strs = []
        cur = 100
        for l in header:
            l = ord(l)
            if l == 100:
                break
            strs.append(s[cur : cur + l])
            cur += l
        return strs
