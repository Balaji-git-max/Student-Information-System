#program for getting an single record in a table
#Studentsinglerecord.py
import oracledb as orc
def singrecord():
    while(True):
        try:
            con=orc.connect("system/RANEMMA@localhost/orcl")
            cur=con.cursor()
            #To get required record
            stno=int(input("Enter student no to view record:"))
            sq="select * from stut where stno=%d"
            cur.execute(sq %(stno))
            print("*" * 50)
            for colinfo in cur.description:
                print("\t{}".format(colinfo[0]), end="\t")
            print()
            print("*" * 50)
            while(True):
                record = cur.fetchone()
                if(record!=None):
                    for val in record:
                        print("\t{}".format(val),end="\t")
                else:
                    print("Record does not exist")
                    break
                print()
            print("*" * 50)
            ch=input("Do you want to view another record(yes/no):")
            if(ch=="no"):
                print("Thx for using Viewing")
                break
        except orc.DatabaseError as db:
            print("Problem at oracle db:",db)
        except ValueError:
            print("Dont't Enter any any alphanumeric &special symbols")

#main prog
#singrecord()
