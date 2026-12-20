def findTime(conversation, infectedCategory):
    n = len(conversation)
    # Doubly linked list over the threads
    prev = list(range(-1, n - 1))
    nxt = list(range(1, n + 1))
    alive = [True] * n
    active = [i for i in range(1, n) if conversation[i] == infectedCategory]
    time = 0

    while active:
        victims = [prev[i] for i in active]
        for v in victims:
            alive[v] = False
            p, q = prev[v], nxt[v]
            if p >= 0:
                nxt[p] = q
            if q < n:
                prev[q] = p
        time += 1
        active = [i for i in active if alive[i] and prev[i] >= 0]

    return time


conversation = input().strip()
infectedCategory = input().strip()
print(findTime(conversation, infectedCategory))
