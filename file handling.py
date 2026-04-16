#Read
f=open(r"C:/Users/Admin/Desktop/Files/programming languages.txt")
content=f.read()
print(content)

#Write
path=r"C:/Users/Admin/Desktop/Files/programming languages.txt"
file=open(path,"w")
file.close()

path=r"C:/Users/Admin/Desktop/Files/programming languages.txt"
lines=["python\n","java\n","c++\n","C\n"]
file=open(path,"w")
file.writelines(lines)
file.close()
