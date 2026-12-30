class KDistinctString:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}

        for s in arr:
            freq[s] = freq.get(s, 0) + 1

        for key, value in freq.items():
            if value == 1:
                k -= 1

                if k == 0:
                    return key

        return ""
    

arr = ["d", "b", "c", "b", "c", "a"]
k = 2

obj = KDistinctString()
print(obj.kthDistinct(arr, k))