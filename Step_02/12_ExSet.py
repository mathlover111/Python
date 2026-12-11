a = {"classA", "classB", "classC"}
b = {"classA", "classD", "classE"}

setDifference = a.difference(b)
print("\na差集:", setDifference)
setDifference = b.difference(a)
print("\nb差集:", setDifference)

setIntersection = a.intersection(b)
print("\n交集:", setIntersection)

setUnion = a.union(b)
print("\n聯集:", setUnion)

setSymmetricDifference = a.symmetric_difference(b)
print("\n對稱差集:", setSymmetricDifference)
