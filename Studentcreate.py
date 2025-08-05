#program for creating a table
#Studentcreate.py
import oracledb as orc
def create():
    try:
        con=orc.connect("system/RANEMMA@localhost/orcl")
        cur=con.cursor()
        #creating table
        cr="create table stut(stno number(4),name varchar2(10),marks number(5,2),colname varchar2(10))"
        cur.execute(cr)
        con.commit()
        print("Table created successfully")
    except orc.DatabaseError as db:
        print("Problem at oracle db:",db)

#mainprog
create()
