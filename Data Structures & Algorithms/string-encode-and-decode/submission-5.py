class Solution:

    def encode(self, strs: List[str]) -> str:
        # first construct header
        n: int= len(strs)
        header = [" " * 3 for _ in range(100)]
        for i in range(n):
            header[i] = str(len(strs[i]))
            if len(header[i]) < 3:
                header[i] += " " * (3 - len(header[i]))
        # print(len("".join(header)))
        code = "".join(header) + "".join(strs)
        # print(header)
        return code

    def decode(self, s: str) -> List[str]:
        header = []
        for i in range(0, 300, 3):
            chunk = s[i : i + 3]
            if chunk == "   ":
                break
            # print(chunk)
            header.append(int(chunk))
        # print(header)
        strs = []
        cur = 300
        for i in range(len(header)):
            nxt = cur + header[i]
            cur_s = s[cur: nxt]
            cur = nxt
            strs.append(cur_s)
        return strs