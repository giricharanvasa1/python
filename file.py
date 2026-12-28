#File handling means creating, opening, reading, writing, and closing files using Python.
#For example, suppose you want to store a student's name and marks.
#Without file handling:
# Data is stored in variables.
#When the program stops, the data is lost.
#With file handling:
# Data is saved in a file.
# Even after closing Python, the data remains.
# You can read it again whenever you need it.


#Why do we use File Handling?
# To store data permanently.
# To read saved information.
# To update existing information.
# To manage text files and other files

#Python has different modes to perform different operations.


#Mode Meaning	   Use
# r	  Read	       Read existing file
# w	  Write	       Create or overwrite a file
# a	  Append	   Add content at the end
# x	  Create	   Create a new file; error if it exists
# r+  Read + Write Read and write
# b	  Binary	   Work with binary files
# t	  Text	       Work with text files (default)


#  "w" deletes existing content before writing.
#  "a" preserves existing content and adds new content.
#  "r" gives an error if the file doesn't exist.


f= open("demo.txt","w")
f.write("hello python\n")
f.write("welocome to file handling")

f = open("demo.txt","a")
f.write("\n python is easy")
f.close()

f =open("demo.txt","r")
data =f.read()

print(data)
f.close()

with open("demo.txt","r") as f:
    data =f.read()
    print(data)
    print(f.read())

#writing data
with open("student.txt","w") as f:
    f.write("name: charan\n")
    f.write("branch: cyber security\n")

#reading data 
with open("student.txt","r")as f:
  print(f.read())