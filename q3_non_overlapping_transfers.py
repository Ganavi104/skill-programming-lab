import heapq
def min_schedules(intervals):
    intervals.sort()
    ends = []  
    for start, end in intervals:
        # A schedule i
        if ends and ends[0] + 1 < start:
            heapq.heapreplace(ends, end)
        else:
            heapq.heappush(ends, end)
    return len(ends)
n = int(input())
m = int(input())  
intervals = [list(map(int, input().split())) for _ in range(n)]
print(min_schedules(intervals))
