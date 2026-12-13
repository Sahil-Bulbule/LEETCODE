
class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = []

        for i in range(len(s)):
            if s[i].isdigit():
                ans.append(chr(ord(s[i-1]) + int(s[i])))
            else:
                ans.append(s[i])

        return ''.join(ans)
