class ToggleBulb:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [False] * 101
        result = []

        for num in bulbs:
            state[num] = not state[num]

        for i in range(101):
            if state[i]:
                result.append(i)

        return result


bulbs = [10,30,20,10]

obj = ToggleBulb()
print(obj.toggleLightBulbs(bulbs))