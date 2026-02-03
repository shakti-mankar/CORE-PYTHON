# index

# s = 'python'

# print (s.index('p'))


# find ()
# y = 'python'

# print(y.find('p'))

# print(y.find('P'))

# ==================================================================================

#replace

# s = 'pythonpp'

# # s1 = s.replace('p','y')

#  print(s.replace('p','y'))

# # print (id(s), id(s1))

# ==================================================================================

# Count

# s = 'python language'

# print(s.count('o'))

# print(s.count('a'))

# print(s.count('A'))

# print(s.count('python'))

#======================================================================================

# JOIN

# s1 = 'python'

# s2 = 'language'

# # p3 = ' '.join([s1,s2])

# p3 = 'seperator'.join([s1,s2])

# print(p3)


#======================================================================================

# split 

# s = 'this is python class'

# print(s.split())

# print(s.split('i'))

# print(s.split('i',1))
# s.


#======================================================================================

# extra 

# s ='python'

# print (s.isnumeric())

# print (s.islower())

# print (s.isprintable())

# print (s.isalpha())


# ====================================================================================

# list 

# mylist = [2,3,5,'python' , 'java']

# print(mylist,type(mylist))

# list2 = ['python', 'java' , 'PHP'] 

# print(max(list2))

# print (min(list2))

# print (sum(list2))  error

# list3 = [10,20,30.5,20.5,10.0]

# list3 = [10,20,30.5,20.5,10+5j]

# # print(max(list3))
# # print(min(list3))

# print(sum(list3))


#====================================================================================================

# METHODS IN LIST


# 1. copy()

# l = [2,4,6,'python','java']
# l1 = l.copy()
# print(l,l1,id(l),id(l1))
# =============================================================================================


# 2. clear()

# l = [2,4,6,'python','java']
# l1 = l.clear()
# print(l,l1,id(l),id(l1))



# error
# s = 'python'

# print(s)
# del s

# print(s)

# ================================================================================================

# 3. append

# l = [2,3,6,'python','java']

# # list.append('element')

# l.appen

# l.append


# ================================================================================================
# 4 insert 

# l = [2,4,6,8]

# l.insert(0,100)
# print(l)

# l.insert(100,'python')   asked in interview

# l.insert(2,[2,3,4,5,6]) 

# print(l)


# ================================================================================================

# 5.pop()

# l = [2,4,6,8,'java']

# print(l.pop())

# print(l.pop(2))
# print(l.pop(5))  out of range
# print(l)

# ================================================================================================


# 6.remove

# l = [2,4,6,8,'python',6,6]

# l.remove(6)

# print(l)

#================================================================================================


# 7.index

l = [2,4,6,8,'python',6,6]

# fl = l.index(6)

# sl = l.index(6,(fl+1))

# print(sl)

  print (l.index(6,(l.index(6)+1)))

# 8.















