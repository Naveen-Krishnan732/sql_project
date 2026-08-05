import pymysql
conn=pymysql.connect(
    host='localhost',
    user='root',
    password='navee@0059',
    database='june2026'
)
cur=conn.cursor()
#sql="create table course(id int primary key,name varchar(20))"
#sql="Insert into course values(1,'Python')"
#sql="Insert into course values(2,'java')"
#sql="Insert into course values(3,'c++')"
#sql="Insert into course values(4,'html')"
sql="Insert into course values(5,'Jango')"
sql="select * from course"
cur.execute(sql)

#row=cur.fetchmany(5)

row=cur.fetchall()
for i in row:
    print(i[0],i[1])


#for i in row:
    #print(i[0],i[1])

#row=cur.fetchone()
#print(row[0],row[1])

conn.commit()
cur.close()
conn.close()
