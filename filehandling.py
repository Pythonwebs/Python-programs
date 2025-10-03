file = open("07.py","r")
for i in file:
    print(i)
    print(file.read())
    print(file.read(1))
    print(file.read(2))
    print(file.readline(1))
    print(file.readline(2))
    print(file.readlines(1))
    print(file.readlines(2))

f = open("armstrong.py","r+")
print(f.read)
f.write("Hello world")


file = open("01.py","r")
for i in file:
    print(i)
    print(file.read(1))
    print(file.read(2))
    print(file.read(3))
    print(file.readline(2))
    print(file.readlines(2))

file = open("01.py","r+")
print(file.read)
file.write('Hello world')
  
    
