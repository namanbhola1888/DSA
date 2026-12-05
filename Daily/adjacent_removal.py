class AdjacentRemoval:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack:
                diff = abs(ord(stack[-1]) - ord(ch))

                if diff == 1 or diff == 25:
                    stack.pop()
                    continue

            stack.append(ch)

        return ''.join(stack)


s = "abc"

obj = AdjacentRemoval()
print(obj.resultingString(s))