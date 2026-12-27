# a. Create, append, read, and count
import os


import os


text = input("Enter a line of text to write: ")
f = open("notes.txt", "w") # i. create and write
f.write(text + "\n")
f.close()

more = input("Enter a line of text to append: ")
f = open("notes.txt", "a") # ii. append
f.write(more + "\n")
f.close()

f = open("notes.txt", "r") # iii. read and display
content = f.read()
f.close()
print("\nContents of notes.txt:")
print(content, end="")

print("Characters:", len(content)) # iv. count
print("Words :", len(content.split()))
print("Lines :", len(content.splitlines()))

# b. Different ways of reading
f = open("notes.txt", "r")
print("\nread() :", repr(f.read())) # i. complete file
f.close()
f = open("notes.txt", "r")
print("readline() :", repr(f.readline())) # ii. first line
f.close()
f = open("notes.txt", "r")
print("readlines() :", f.readlines()) # iii. all lines as a list
f.close()
f = open("notes.txt", "r")
num = 1
for line in f: # iv. lines with numbers
    print(num, ":", line, end="")
    num += 1
f.close()

# c. Copy a file and verify
src = open("notes.txt", "r") # i. copy
dst = open("copy.txt", "w")
dst.write(src.read())
src.close()
dst.close()
f1 = open("notes.txt", "r")
f2 = open("copy.txt", "r")
data1 = f1.read()
data2 = f2.read()
f1.close()
f2.close()
if data1 == data2: # ii. verify
    print("\nCopy verified: both files have the same contents")
else:
    print("\nCopy failed: the contents differ")
    print("notes.txt:\n" + data1, end="") # iii. display both
    print("copy.txt:\n" + data2, end="")
    print("Size of notes.txt:",         os.path.getsize("notes.txt"), "bytes") # iv. sizes
    print("Size of copy.txt :", os.path.getsize("copy.txt"), "bytes")