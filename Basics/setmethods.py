#sets methods 

# 1.union()

# s1 = {1,2,3,4,5}

# s2 = {4,5,6,7,8,9}

# print(s1.union(s2))


# 2. intersection

# s1 = {1,2,3,4,5}

# s2 = {4,5,6,7,8,9}

# print(s1.intersection(s2))

# 3. difference

# s1 = {1,2,3,4,5}

# s2 = {4,5,6,7,8,9}

# print(s1.difference(s2))

# 4. symetric differnce // opposite of intersection 

# s1 = {1,2,3,4,5}

# s2 = {4,5,6,7,8,9}

# print(s1.symmetric_difference(s2))

# # 5. intersection update

# s1 = {1,2,3,4,5}

# s2 = {4,5,6,7,8,9}

# print(s1.intersection_update(s2))

# print(s1)

# # 6. difference update

# s1 = {1,2,3,4,5}

# s2 = {4,5,6,7,8,9}

# print(s1.difference_update(s2))

# print(s1)


# 7. symetric update

# s1 = {1,2,3,4,5}

# s2 = {4,5,6,7,8,9}

# print(s1.symmetric_difference_update(s2))

# print(s1)


#8. subset // 9.superset

# s1 = {1,2,3,4,5,6,7,8,9,10}

# s2 = {4,5,6,7}

# print(s1.issubset(s2))

# print(s2.issubset(s1))

# print(s2.issuperset(s1))

# print(s1.issuperset(s2))

# 10.disjoint

# s1 = {1,2,3,4,5}

# s2 = {4,5,6,7,8,9}

# print(s1.isdisjoint(s2))


# 11. add / update / remove
s = {1,2,3,4}
s.add('python')
print(s)
#======================================
s.update(['java','php'])
 
print(s)
#======================================
s.remove('java')

print(s)
#======================================

# s.remove('java')
s.discard('java')

print(s)

#======================================

s.pop()
print(s)

s.pop()
print(s)

s.pop()
print(s)

#==========================================






















