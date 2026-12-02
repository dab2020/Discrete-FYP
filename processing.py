import random
import math

def loadmails(filename):
    edges = set()
    with open(filename, "r") as file:
        for line in file:
            u, v = map(int, line.split())
            if u != v:
                edges.add((u, v))

    return edges

def loaddept(filename):
    departments = {}
    with open(filename, "r") as file:
        for line in file:
            node, dept = map(int, line.split())
            departments[node] = dept
    return departments

def rankdept(edges, departments):
    counts = {}
    for dept in departments.values():
        counts[dept] = 0
    for u, v in edges:
        if departments[u] == departments[v]:
            dept = departments[u]
            counts[dept] += 1

    ranked = sorted(counts, key=lambda d: (-counts[d], d))
    return ranked[:20]



def subgraph(edges, departments, dept):
    nodes = set()
    deptedges = set()
    for node in departments:
        if departments[node] == dept:
            nodes.add(node)
    for u, v in edges:
        if u in nodes and v in nodes:
            deptedges.add((u, v))
    return nodes, deptedges





def encode(a, b, c, edges):
    code = 0
    if (a, b) in edges:
        code += 1
    if (a, c) in edges:
        code += 2
    if (b, a) in edges:
        code += 4
    if (b, c) in edges:
        code += 8
    if (c, a) in edges:
        code += 16
    if (c, b) in edges:
        code += 32
    return code


def canonical(a, b, c, edges):
    codes = []
    codes.append(encode(a, b, c, edges))
    codes.append(encode(a, c, b, edges))
    codes.append(encode(b, a, c, edges))
    codes.append(encode(b, c, a, edges))
    codes.append(encode(c, a, b, edges))
    codes.append(encode(c, b, a, edges))
    return min(codes)



def triadclass(a, b, c, edges):
    classes = [3, 6, 7, 10, 11, 15, 21,
               23, 25, 27, 30, 31, 63]

    code = canonical(a, b, c, edges)

    if code in classes:
        return classes.index(code) + 1

    return 0



def getneighbours(nodes, edges):
    neighbours = {}

    for node in nodes:
        neighbours[node] = set()

    for u, v in edges:
        neighbours[u].add(v)
        neighbours[v].add(u)

    return neighbours



def counttriads(nodes, edges):
    neighbours = getneighbours(nodes, edges)
    triads = set()
    counts = [0] * 13

    for node in nodes:
        nearby = list(neighbours[node])

        for i in range(len(nearby)):
            for j in range(i + 1, len(nearby)):
                group = (node, nearby[i], nearby[j])
                group = tuple(sorted(group))
                triads.add(group)

    for a, b, c in triads:
        cls = triadclass(a, b, c, edges)

        if cls != 0:
            counts[cls - 1] += 1

    return counts




def randomize(edges, attempts, seed):
    rng = random.Random(seed)
    newedges = edges.copy()
    edgelist = sorted(newedges)

    for i in range(attempts):
        x, y = rng.sample(range(len(edgelist)), 2)

        a, b = edgelist[x]
        c, d = edgelist[y]

        if a == d or c == b:
            continue

        if (a, d) in newedges or (c, b) in newedges:
            continue

        newedges.remove((a, b))
        newedges.remove((c, d))

        newedges.add((a, d))
        newedges.add((c, b))

        edgelist[x] = (a, d)
        edgelist[y] = (c, b)

    return newedges


def getdegrees(nodes, edges):
    indegree = {}
    outdegree = {}

    for node in nodes:
        indegree[node] = 0
        outdegree[node] = 0

    for u, v in edges:
        outdegree[u] += 1
        indegree[v] += 1

    return indegree, outdegree


def verifydegrees(nodes, edges, newedges):
    oldin, oldout = getdegrees(nodes, edges)
    newin, newout = getdegrees(nodes, newedges)

    assert oldin == newin
    assert oldout == newout
    assert len(edges) == len(newedges)




def generaterandom(nodes, edges, randomcount, swap, R):
    results = []
    rng = random.Random(R)

    for i in range(randomcount):
        seed = rng.randrange(1000000000)

        newedges = randomize(edges, swap * len(edges), seed)

        verifydegrees(nodes, edges, newedges)

        counts = counttriads(nodes, newedges)
        results.append(counts)

    return results



def zscores(counts, randomcounts):
    scores = []

    for i in range(13):
        values = []

        for graph in randomcounts:
            values.append(graph[i])

        mean = sum(values) / len(values)

        total = 0

        for value in values:
            total += (value - mean) ** 2

        sd = math.sqrt(total / len(values))

        if sd == 0:
            z = 0
        else:
            z = (counts[i] - mean) / sd

        scores.append(z)

    return scores

