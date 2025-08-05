#program for updating the values in the table
#Studentupdate
import oracledb as orc
def update():
    while(True):
        try:
            con=orc.connect("system/RANEMMA@localhost/orcl")
            cur=con.cursor()
            stno=int(input("Enter student number:"))
            marks=float(input("Enter student marks:"))
            colname=input("Enter student colname:")
            ud="update stut set marks=%f,colname='%s' where stno=%d"
            cur.execute(ud %(marks,colname,stno))
            con.commit()
            print("{} is updated".format(cur.rowcount))
            ch=input("Do you want to update another record(yes/no):")
            if(ch=="no"):
                print("Thx for using updation")
                break
        except orc.DatabaseError as db:
            print("Problem at oracle db:",db)
        except ValueError:
            print("Don't enter alphanumerics and special symbols")

#main prog
#update()