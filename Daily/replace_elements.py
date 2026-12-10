class ReplaceElements:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i


        for old, new in operations:
            idx = pos[old]

            nums[idx] = new

            del pos[old]
            pos[new] = idx

        return nums



nums = [1, 2, 4, 6]
operations = [[1, 3], [4, 7], [6, 1]]

obj = ReplaceElements()
print(obj.arrayChange(nums, operations))