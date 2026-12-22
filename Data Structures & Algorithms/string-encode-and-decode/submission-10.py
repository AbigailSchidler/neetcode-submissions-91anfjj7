class Solution:

    def encode(self, strs: List[str]) -> str:
        # encode by str len, then str (02hi4heya)
        res = ""
        for s in strs:
            res += "c: " + str(len(s)) + " s: " + s
        return res

    def decode(self, s: str) -> List[str]:
        # read through string and create strs again
        print(s)
        strs = []
        i = 0
        iteration = 0
        while i < len(s):
            i += 3
            j = s.find(" s:", iteration)
            l = int(s[i:j])
            if l == 0:
                strs.append("")
                i = j + 4
            else:
                i = j + 4
                strs.append(s[i:(i+l)])
                i += l
            iteration = j + 1
        return strs