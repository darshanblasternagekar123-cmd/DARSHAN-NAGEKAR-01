# a. List of n integers
n = int(input("Enter the number of integers: "))
nums = []
for i in range(n):
    nums.append(int(input("Enter integer " + str(i + 1) + ": ")))
print("List:", nums)


pos = int(input("Enter the position to insert at: "))
val = int(input("Enter the element to insert: "))
nums.insert(pos, val) # i. insert
print("After insert :", nums)

val = int(input("Enter the element to delete: "))
if val in nums:
    nums.remove(val) # ii. delete
    print("After delete :", nums)
else:
    print(val, "is not in the list")

nums.sort() # iii. sort ascending
print("After sort :", nums)
nums.reverse() # iv. reverse
print("After reverse:", nums)

# b. Tuple of student names
names = ("Ananya", "Rahul", "Divya", "Rahul", "Kiran")
print("\nTuple of names:", names) # i. display
name = input("Enter a name to count: ")
print(name, "occurs", names.count(name), "time(s)") # ii. count
name = input("Enter a name to find: ")
if name in names:
    print(name, "is at index", names.index(name)) # iii. index
else:
    print(name, "is not in the tuple")

# c. Dictionary: USN -> Name
students = {"4MT26CS001": "Ananya", "4MT26CS002": "Rahul"}
students["4MT26CS003"] = "Divya" # i. add
students["4MT26CS002"] = "Rahul K" # ii. update
del students["4MT26CS001"] # iii. delete
print("\nKeys :", list(students.keys())) # iv. display keys and values
print("Values:", list(students.values()))
for usn, nm in students.items():
    print(usn, ":", nm)

# d. Functions that accept a list, a tuple, and a dictionary
def show_list(L):
    print("List contents :", end=" ")
    for x in L:
        print(x, end=" ")
    print()

def show_tuple(T):
    print("Tuple contents:", end=" ")
    for x in T:
        print(x, end=" ")
    print()

def show_dict(D):
    print("Dictionary contents:")
    for k, v in D.items():
        print(" ", k, "->", v)
    
print()
show_list(nums)
show_tuple(names)
show_dict(students)