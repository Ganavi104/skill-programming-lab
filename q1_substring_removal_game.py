def find_winner(s):
    for ch in s:
        if ch in "aeiou":
            return "Alex"
    return "Chris"


n = int(input())
for _ in range(n):
    print(find_winner(input().strip()))
