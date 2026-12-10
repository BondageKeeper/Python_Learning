#there are shallow and deep copies. shallow copies have the same child objects, for example:
#here are shallow copies
xs = [[1,2,3],[4,5,6],[7,8,9]]
ys = list(xs)

#print(ys) #there are no changes

xs.append(['new sublist'])
print(xs)
print(ys) # there are no changes

#byt what if we modify one of the child objects in xs:
xs[1][0] = 'X'
print(xs)
print(ys) #here there are changes because both lists share the same child objects.

#and here are deep copies:
import copy
xs2 = [[1,2,3],[4,5,6],[7,8,9]]
zs = copy.deepcopy(xs2) #here we use deepcopy function
#if we want a modification to one of the child objects in the original object(xs), we will se that this modification won't affect the
#deep copy (zs):
xs2[1][0] = 'X'
print(xs2)
print(zs) #there are no changes again




















