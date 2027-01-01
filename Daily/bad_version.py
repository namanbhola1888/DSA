class BadVersion:

    def __init__(self, bad):
        self.bad = bad

    def isBadVersion(self, version: int) -> bool:
        return self.bad == version or version > self.bad


    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n

        while left<right:
            mid = left + (right - left) // 2

            if self.isBadVersion(mid):
                right = mid

            else:
                left = mid + 1

        return left
                

n = 5
bad = 4

obj = BadVersion(bad)
print(obj.firstBadVersion(n))