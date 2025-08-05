#program for getting all the records from the table using oracle db
#Studentallrecords.py
import oracledb as orc
def allrecords():
    try:
        con=orc.connect("system/RANEMMA@localhost/orcl")
        cur=con.cursor()
        #to get all records of a table
        aq="select * from stut"
        cur.execute(aq)
        print("*" * 50)
        for colinfo in cur.description:
            print("\t{}".format(colinfo[0]), end="\t")
        print()
        print("*" * 50)
        records=cur.fetchall()
        for record in records:
            for val in record:
                print("\t{}".format(val),end="\t")
            print()
        print("*"*50)
    except orc.DatabaseError as db:
        print("Problem at oracle db:",db)
    except ValueError:
        print("Don't enter alphanumerics and special symbols")

#mainprog
#allrecords()