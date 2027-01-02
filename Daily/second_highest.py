class SecondHighest:
    def secondHighest(self, s: str) -> int:
        n = len(s)
        maximum = -1
        second_max = -1

        for i in range(n):
            if s[i].isdigit():
                if int(s[i]) > maximum:
                    second_max = maximum
                    maximum = int(s[i])

                elif int(s[i]) > second_max and int(s[i]) < maximum:
                    second_max = int(s[i])

        return second_max


    def secondHighest_methodII(self, s: str) -> int:
        digit = set(int(c) for c in s if c.isdigit())
        if len(digit) < 2:
            return -1

        return sorted(digit)[-2]
    

s = "sjhtz8344"

obj = SecondHighest()
print(obj.secondHighest(s))
print(obj.secondHighest_methodII(s))