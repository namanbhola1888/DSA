class TotalAppeal:

    # Brute Force

    # def appealSum(self, s: str) -> int:
    #     n = len(s)
    #     total = 0

    #     for i in range(n):
    #         for j in range(i, n):
    #             sub = s[i: j+1]
    #             print(f"Sub: {sub}", end="  ")
    #             total += len(set(sub))
    #             print(f"total: {total}")

    #     return total

    def appealSum(self, s: str) -> int:
        n = len(s)
        total = 0
        last = {}

        for i, ch in enumerate(s):
            prev = last.get(ch, -1)
            total += (i-prev) * (n-i)
            last[ch] = i

        return total


s = "abbca"

obj = TotalAppeal()
print(obj.appealSum(s))