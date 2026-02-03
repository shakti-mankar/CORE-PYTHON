# l = [10, 20 , 'python', 30 ,'java']

# fs= frozenset(l)

# print(fs)
# print(type(fs))

# # print(max(fs))  error

# print(min(fs)) error 

# print(sum(fs)) error 

# print(len(fs))

# print(type(fs)) 

# print (id(fs))

# =====================================================
# methods 

# 1.copy


# l = [10, 20 , 'python', 30 ,'java']

# fs1 = [1,2,'php','java','js','python']
# fs1 = frozenset()

# fs2= frozenset(l)

# fs1 = fs2.copy()

# print(fs,fs1)

# print(id(fs1),id(fs))

# 2 union 
# print(fs1.union(fs2))

# 3 intersection 

# print(fs1.intersection(fs2))

# 4 difference 

# print(fs1.difference(fs2))

# 5 symetric_difference 

# print(fs1.symmetric_difference(fs2))

# disjoint 

# l = [10, 20 , 'python', 30 ,'java']

# fs1 = [1,2,'php','java','js','python']
# fs1 = frozenset()

# fs2= frozenset(l)

# print(fs1.isdisjoint(fs2))

# superset

fs1 = [1,2,3,4,5,6,7,8,9]

fs2 = [1,2,3,4,5]

fs1 =frozenset()
fs2 = frozenset()


print(fs1.issuperset(fs2))

print(fs2.issuperset(fs1))

print(fs1.issubset(fs2))


