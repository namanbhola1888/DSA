class MinDeletion:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        for c in s:
            freq[c] = freq.get(c, 0) + 1

        counts = sorted(list(freq.values()))

        d = len(counts) - k

        if d <= 0:
            return 0

        else:
            return sum(counts[:d])


s = "abc"
k = 2

obj = MinDeletion()
print(obj.minDeletion(s, k))