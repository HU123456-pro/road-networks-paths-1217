import gc
import os
from _heapq import heappop, heappush, heapify


def solve(data):
    numbers = map(int, data.split())
    answers = []
    for _ in range(next(numbers)):
        n, m, s = next(numbers), next(numbers), next(numbers)
        dist = [10**15] * n
        queue = []
        for _ in range(s):
            hub = next(numbers)
            dist[hub] = 0
            queue.append(hub)
        heapify(queue)
        roads = [[] for _ in range(n)]
        for _, u, v, length in zip(range(m), numbers, numbers, numbers):
            roads[u].append((v, length))

        count = total = 0
        while queue:
            # The low 13 bits fit all node IDs, preserving distance order.
            entry = heappop(queue)
            cost, u = entry >> 13, entry & 8191
            if dist[u] != cost:
                continue
            count += 1
            total += cost
            if count == n:
                break
            for v, length in roads[u]:
                candidate = cost + length
                if candidate < dist[v]:
                    dist[v] = candidate
                    heappush(queue, (candidate << 13) | v)
        answers.append(f"{count} {total}")
    return "\n".join(answers) + "\n"


# All map structures are acyclic and released by reference counting.
gc.disable()
name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as source:
    answer = solve(source.read())
with open("/output/" + name[:-3] + ".out", "w") as output:
    output.write(answer)
