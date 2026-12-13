class DigitReplacement:
    def replaceDigits(self, s: str) -> str:
        s = list(s)

        for i in range(1, len(s), 2):
            # ch = s[i-1]
            # new_char = chr(ord(ch) + int(s[i]))

            s[i] = chr(ord(s[i-1]) + int(s[i]))

        return ''.join(s)



s = "a1c1e1"

obj = DigitReplacement()
print(obj.replaceDigits(s))