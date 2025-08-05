#program for getting modules and perform project
from Studentmenu import stumenu
from Studentadd import insert
from Studentdelete import delete
from Studentupdate import update
from Studentsearch import search
from Studentsinglerecord import singrecord
from Studentallrecords import allrecords
while(True):
    try:
        stumenu()
        ch=int(input("Enter Ur choice:"))
        match(ch):
            case 1:
                insert()
            case 2:
                delete()
            case 3:
                update()
            case 4:
                search()
            case 5:
                singrecord()
            case 6:
                allrecords()
            case 7:
                print("Thx for using program")
                break
            case _:
                print("\tUr selection of option is wrong-try again")
    except ValueError:
        print("Do not Enter any alphanumerics & special symbols")