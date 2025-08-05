#program for getting an search record
#Studentsearch.py
import oracledb as orc
def search():
    try:
        print("STUDENT SEARCH SUCCESSFULLY")

    except orc.DatabaseError as db:
        print("Problem at Oracle db:",db)