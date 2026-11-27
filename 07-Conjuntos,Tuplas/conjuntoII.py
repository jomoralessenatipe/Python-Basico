A = {1,2,3}
B = {3,4,5}
"UNION"
print("UNION", A.union(B))
"INTERSECCION"
print("INTERSECCION", A.intersection(B))
"DIFERENCIA"
print("DIFERENCIA", A - B)
print("DIFERENCIA", A.difference(B))
"DIFERENCIA SIMETRICA"
print("DIFERENCIA SIMETRICA", A.symmetric_difference(B))
print("DIFERENCIA SIMETRICA", A.union(B) - A.intersection(B))