A = {"a", 1, 7, "c"}
B = {1, 2, 3, 4}
C = {"a", "b", "c"}
D = {2, 3, "b"}

print(((C.intersection(D)).union((A.intersection(B)))).symmetric_difference(B))
