#create and write file

f= open("employee.txt", "w")
f.write("Employee 1 ")
f.write("\nEmployee 2 ")
f.write("\nEmployee 3 ")
f.close()
print("File Created ")

f=open ("employee.txt", "r")
constant = f.read ()
print(constant)
f.close()   

#append file 
f=open("employee.txt", "a")
f.write("\nEmployee 4")
f.write("\nEmployee 5")
f.write
f.close()