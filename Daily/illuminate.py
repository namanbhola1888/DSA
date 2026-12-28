class IlluminateRoad:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        visible = [False] * n
        diff = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n-1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        count = 0
        for i in range(n):
            count += diff[i]
            visible[i] = count > 0

        bulbs = 0
        for i in range(n):
            if visible[i] == True:
                continue

            else:
                bulbs += 1

                for j in range(i, min(n, i+3)):
                    visible[j] = True

        return bulbs


lights = [0, 0, 0, 2, 0]

obj = IlluminateRoad()
print(obj.minLights(lights))