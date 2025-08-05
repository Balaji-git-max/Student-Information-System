#program for insert values in table
#Studentadd.py
import oracledb as orc
def insert():
    while(True):
        try:
            con=orc.connect("system/RANEMMA@localhost/orcl")
            cur=con.cursor()
            #for inserting values to table
            stno=int(input("Enter student number:"))
            name=input("Enter student name:")
            marks=float(input("Enter student marks:"))
            colname=input("Enter student colname:")
            ir="insert into stut values(%d,'%s',%f,'%s')"
            cur.execute(ir %(stno,name,marks,colname))
            con.commit()
            print("\t{} row inserted".format(cur.rowcount))
            ch=input("Do you want to enter another record(yes/no):")
            if(ch=="no"):
                print("Thx for using insertion")
                break
        except orc.DatabaseError as db:
            print("problem at oracle db:",db)
        except ValueError:
            print("DON'T ENTER ALPHANUMERICS AND SPECIAL SYMBOLS")

#mainprog
#insert()