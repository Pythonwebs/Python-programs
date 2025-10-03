# import sqlite3 
# a = sqlite3.connect('data.db')
# b = a.cursor()
# b.execute('create table emp (ename varchar(20),empno number(10),esal number(20))')
# b.execute('''insert into emp values ('adi',444,98899999)''')
# b.execute('''insert into emp values ('ram',445,98899999)''')
# b.execute('''insert into emp values ('Bhargav',446,98899999)''')
# a.commit()
# a.close()


import sqlite3 
a = sqlite3.connect('data.db')
b = a.cursor()
out = b.execute('''select * from emp''')
print(out.fetchall())
a.commit()
a.close()