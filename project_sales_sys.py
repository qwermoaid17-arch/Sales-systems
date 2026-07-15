import pymysql as sql
from sales_sys_contact import CREATE
from sales_sys_func import INSERT_1, INSERT_2, SHOW, UPDATE, Debts, Delete, show_statistics

db = None

try:

    db = sql.connect(
        host = "localhost",
        user = "root",
        password = "",
        charset='utf8mb4'
    )

    cr = db.cursor()

    CREATE(cr, db)

    while True:


        show = """1 => Add a sales process
2 => add new product
3 => show all products
4 => update product
5 => Debt adjustment
6 => delete product
7 => show statistics
0 => exit"""

        print(show, "\n")

        how = input("what do you want to do?: (0=> exit) :  ")

        if how == "0":

            break

        if how == "1":

            INSERT_1(cr, db)

        elif how == "2":

            INSERT_2(cr, db)

        elif how == "3":

            SHOW(cr)

        elif how == "4":

            UPDATE(cr, db)

        elif how == "5":

            Debts(cr, db)

        elif how == "6":

            Delete(cr, db)

        elif how == "7":

            show_statistics(cr)

        else:

            print("Invalid input")

    db.commit()


except sql.Error as er:

    print("Error ", er)

finally:

    if db:

        db.close()