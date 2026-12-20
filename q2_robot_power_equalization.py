def equalize(power):
    power.sort()
    median = power[len(power) // 2]
    return sum(abs(p - median) for p in power)


n = int(input())
power = [int(input()) for _ in range(n)]
print(equalize(power))
