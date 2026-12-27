# a. Tuple of n integers
n = int(input("Enter the number of integers: "))
temp = []
for i in range(n):
    temp.append(int(input("Enter integer " + str(i + 1) + ": ")))
t = tuple(temp)
print("Tuple :", t) # i. display
print("Maximum:", max(t), " Minimum:", min(t)) # ii. max and min
x = int(input("Enter the element to count: "))
print(x, "occurs", t.count(x), "time(s)") # iii. count
x = int(input("Enter the element to find: "))
if x in t:
    print(x, "is at index", t.index(x)) # iv. index
else:
    print(x, "is not in the tuple")
# b. Two sets of integers
A = set()
for item in input("\nEnter the elements of set A: ").split():
    A.add(int(item))
B = set()
for item in input("Enter the elements of set B: ").split():
    B.add(int(item))
print("A =", A, " B =", B)
print("Union :", A | B) # i.
print("Intersection :", A & B) # ii.
print("Difference A - B :", A - B) # iii.
print("Symmetric difference:", A ^ B) # iv.
# c. Dictionary: Employee ID -> Employee Name
emp = {101: "Arjun", 102: "Meera", 103: "Sahil"}
emp[104] = "Nisha" # i. add
emp[102] = "Meera S" # ii. update
del emp[103] # iii. delete
print("\nEmployees:", emp)
eid = int(input("Enter the Employee ID to search: "))
if eid in emp: # iv. search
    print("Employee", eid, "is", emp[eid])
else:
    print("Employee", eid, "not found")