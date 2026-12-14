class UniqueNumber:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0

        for num in nums:
            result ^= num

        return result
        

nums = [2, 2, 1]

obj = UniqueNumber()
print(obj.singleNumber(nums))