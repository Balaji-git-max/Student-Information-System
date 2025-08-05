#program for deleting a record
#Studentdelete.py
import oracledb as orc
def delete():
    while(True):
        try:
            con=orc.connect("system/RANEMMA@localhost/orcl")
            cur=con.cursor()
            #deleting a record based on stno
            stno=int(input("Enter a student no u want to delete: "))
            dq="delete from stut where stno=%d" %(stno)
            cur.execute(dq)
            con.commit()
            print("\t{} is deleted".format(cur.rowcount))
            ch=input("Do you want to delete another record(yes/no):")
            if(ch=="no"):
                print("Thx for using delete operation")
                break
        except orc.DatabaseError as db:
            print("Problem at oracle db:",db)
        except ValueError:
            print("Don't enter alphanumerics and special symbols")

#mainprog
#delete()