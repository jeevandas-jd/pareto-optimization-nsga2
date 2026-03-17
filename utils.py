# utils.py

def dominates(a, b):
    return (a[1] <= b[1] and a[2] <= b[2]) and (a[1] < b[1] or a[2] < b[2])


def fast_non_dominated_sort(pop):
    S, n, rank = {}, {}, {}
    fronts = [[]]

    for p in pop:
        S[p] = []
        n[p] = 0

        for q in pop:
            if dominates(p, q):
                S[p].append(q)
            elif dominates(q, p):
                n[p] += 1

        if n[p] == 0:
            rank[p] = 0
            fronts[0].append(p)

    i = 0
    while fronts[i]:
        next_front = []
        for p in fronts[i]:
            for q in S[p]:
                n[q] -= 1
                if n[q] == 0:
                    rank[q] = i + 1
                    next_front.append(q)
        i += 1
        fronts.append(next_front)

    return fronts[:-1]


def crowding_distance(front):
    distance = {p: 0 for p in front}

    for m in range(1, 3):
        front.sort(key=lambda x: x[m])
        distance[front[0]] = float("inf")
        distance[front[-1]] = float("inf")

        for i in range(1, len(front) - 1):
            distance[front[i]] += (
                front[i + 1][m] - front[i - 1][m]
            )

    return distance
