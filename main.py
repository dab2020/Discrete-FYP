
from processing import loadmails, loaddept, rankdept, subgraph, counttriads, randomize, verifydegrees, generaterandom, zscores
from visual import plotresults

R = 3013 + 3170 + 1004
print("R is: ", R)
pair = R % 190
print("Pair is: ", pair)
randomcount = 20 + (R % 31)
print("Random is: ", randomcount)
swap = 5 + (R % 6)
print("Swap is : ", swap)


edges = loadmails("email-Eu-core.txt")

departments = loaddept(
    "email-Eu-core-department-labels.txt"
)

print("Total cleaned edges:", len(edges))
print("Total employees:", len(departments))
print("Total departments:", len(set(departments.values())))





top20 = rankdept(edges, departments)

print("Top 20 departments:", top20)


pairs = []

for i in range(20):
    for j in range(i + 1, 20):
        pairs.append((i, j))

a, b = pairs[pair]

deptA = top20[a]
deptB = top20[b]

print("Department A:", deptA)
print("Department B:", deptB)



nodesA, edgesA = subgraph(edges, departments, deptA)
nodesB, edgesB = subgraph(edges, departments, deptB)

print("Department A:")
print("Nodes:", len(nodesA))
print("Edges:", len(edgesA))

print("Department B:")
print("Nodes:", len(nodesB))
print("Edges:", len(edgesB))

print("Swap attempts A:", swap * len(edgesA))
print("Swap attempts B:", swap * len(edgesB))




countsA = counttriads(nodesA, edgesA)
countsB = counttriads(nodesB, edgesB)

print("\nTriad counts:")

print("Class\tDept A\tDept B")

for i in range(13):
    print(i + 1, "\t", countsA[i], "\t", countsB[i])

print("Total triads A:", sum(countsA))
print("Total triads B:", sum(countsB))




randomA = randomize(edgesA, swap * len(edgesA), R)
randomB = randomize(edgesB, swap * len(edgesB), R)

randomcountsA = generaterandom(
    nodesA, edgesA, randomcount, swap, R
)

randomcountsB = generaterandom(
    nodesB, edgesB, randomcount, swap, R
)

print("Random graphs generated for A:", len(randomcountsA))
print("Random graphs generated for B:", len(randomcountsB))

print("First random graph A:")
print(randomcountsA[0])

print("First random graph B:")
print(randomcountsB[0])




scoresA = zscores(countsA, randomcountsA)
scoresB = zscores(countsB, randomcountsB)

print("\nZ-Scores:")
print("Class\tDept A\tDept B")

for i in range(13):
    print(i + 1, "\t",
          round(scoresA[i], 2), "\t",
          round(scoresB[i], 2))



plotresults(scoresA, scoresB, deptA, deptB, R)