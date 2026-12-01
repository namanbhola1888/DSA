from math import gcd

class UglyNumberIII:

    # Linear Approach

    # def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
    #     count = 0
    #     num = 1

    #     while True:
    #         if any(num % x == 0 for x in (a,b,c)):
    #             count += 1

    #         if count == n:
    #             return num

    #         num += 1
            
    #     return -1
    


    # Binary Search + Inclusion-Exclusion Appraoch 

    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x, y):
            return (x*y) // gcd(x, y)

        def count(x):
            ab = lcm(a,b)
            ac = lcm(a,c)
            bc = lcm(b,c)

            abc = lcm(ab, c)

            return (
                x // a + x // b + x // c
                - x // ab - x // ac - x // bc
                + x // abc
            )

        low, high = 1, 2 * 10**9

        while low < high:
            mid = (low + high) // 2

            if count(mid) >= n:
                high = mid

            else:
                low = mid + 1

        return low

    

n = 4
a = 2
b = 3
c = 4

obj = UglyNumberIII()
print(obj.nthUglyNumber(n, a, b, c))