class Switcher:
    def bulbSwitch(self, n: int) -> int:
        return int(abs(n ** 0.5))

n = 3

obj = Switcher()
print(obj.bulbSwitch(n))