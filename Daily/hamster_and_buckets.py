class HamsterBuckets:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        buckets = 0

        for i in range(len(hamsters)):
            if hamsters[i] == 'H':

                if i > 0 and hamsters[i-1] == 'B':
                    continue

                if i+1 < len(hamsters) and hamsters[i+1] == '.':
                    buckets += 1
                    hamsters[i+1] = 'B'

                elif i > 0 and hamsters[i-1] == '.':
                    buckets += 1
                    hamsters[i-1] = 'B'

                else:
                    return -1
                    
        return buckets


hamsters = "H..H"

obj = HamsterBuckets()
print(obj.minimumBuckets(hamsters))