def check(value):

    try:

        if value == "#":

            return value

        elif value == '0':

            return value

        elif value =="":

            return False

        else:

            value = int(value)

            return value

    except ValueError:

        return False



def check_2(value):

    try:

        if value == "":

            return False

        elif value == "0":

            return value
            
        else:

            value = int(value)

            return True


    except ValueError:

        print('Invalid input. Please enter an integer.')

        return False

def check_3(value):

    try:

        g = ['1', 'cash', '2', 'card', '3', 'Debt', '4' ,'transfer'  ,'0']

        if value in g:

            return value
        
        else:

            print("Invalid input.")

            return False


    except ValueError:

        print('Invalid input. Please enter an integer.')

        return False

def check_4(value):

    try:

        g = ['1', '2',  '3',  '4' ,'0']

        if value in g:

            return value
        
        else:

            print("\n Invalid input. please enter a number between 0 and 4. \n")

            return False


    except ValueError:

        print('Invalid input. Please enter an integer.')

        return False

def check_5(value):

    try:

        g = ['1', '5', '2', '3', '4' ,'0']

        if value in g:

            return value
        
        else:

            print("Invalid input.")

            return False


    except ValueError:

        print('Invalid input. Please enter an integer.')

        return False
    
def check_6(value):

    try:

        g = ['1', '2' ,'0']

        if value in g:

            return value
        
        else:

            print("Invalid input.")

            return False


    except ValueError:

        print('Invalid input. Please enter an integer.')

        return False

def check_7(value):
    try:
        # الحروف + جميع الرموز الشائعة
        g = "asdfghjklqwertyuiopmnbvcxzQWERTYUIOPASDFGHJKLZXCVBNM!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"

        for i in g:
            if i in value:   # إذا وجد أي حرف أو رمز من g داخل value
                return False

        # إذا لم يوجد أي حرف أو رمز من g داخل value

        else:

            return value

    except ValueError:

        print('Invalid input. Please enter an integer.')
        
        return False

def check_8(value):

    try:

        g = ['1', '2', '3', '0']

        if value in g:

            return value
        
        else:

            print("Invalid input.")

            return False


    except ValueError:

        print('Invalid input. Please enter an integer.')

        return False

def check_9(value):

    try:

        g = ['1', '2']

        if value in g:

            return value
        
        else:

            print("Invalid input.")

            return False


    except ValueError:

        print('Invalid input. Please enter an integer.')

        return False
    

def INSERT_1(cr, db):

    while True:

        ho = 0

        step = 2

        while True:

            if step == 2:

                u= []

                cr.execute("SELECT id, name_product, price_product, selling_price FROM products")

                o = cr.fetchall()

                for row in o:

                    print(f" id : {row[0]}, name_product: {row[1]} / price_product: {row[2]} / selling_price: {row[3]}")

                    u.append(str(row[0]))
            
                b = input("Enter product id: (0=> back) ")

            if b == "0":

                ho = 1

                break

            elif b not in u:

                print("The product does not exist.")

                continue

            else:

                cr.execute("SELECT name_product FROM products WHERE id  = (%s)", (b,))

                i= cr.fetchone()

                b = i[0]

            # cr.execute("SELECT quantity_product FROM products WHERE name_product = (%s)", (b,))

            # r = cr.fetchone()

            cr.execute("SELECT name_product, quantity_product FROM products WHERE name_product  = (%s)", (b,))

            row = cr.fetchone()

            # for row in cr.fetchall():

            if row == None:

                print("The product does not exist.")

                sh = '''To exit, press 1. To return, press 2.'''

                print(sh)

                shoo = input("What do you choose? ")

                if shoo == "1":

                    ho = 1

                    break

                elif shoo == "2":

                    continue

            elif row [1] < 1:

                print("The quantity has run out.")

                sho = '''To exit, press 1. To return, press 2.'''

                print(sho)

                shoo = input("What do you choose? ")


                if shoo == "1":

                    ho = 1

                    break

                elif shoo == "2":

                    continue

            elif row[1] >= 1:
                    
                cr.execute("SELECT selling_price FROM products WHERE name_product = (%s)", (b,))

                for c in cr.fetchall():

                    c = c[0]

                    if c == None:

                        print("There is no set selling price for this product.")

                        while True:

                            c = input("Enter product price: ")

                            if check(c) == False:

                                continue

                            elif check(c) != False:

                                c = int(c)

                                break

                    elif c != None:

                        c = c

                        print(f"The selling price for this product is: {c}")

                c = c 

                if c == 0:

                    break

                while True:

                    d = input("Enter product quantity: (0=> back) ")

                    if check_2(d) == False:

                        continue

                    elif check_2(d) != False:

                        d = int(d)

                        break

                if d > row[1]:

                    print(f"The quantity you entered is greater than the available quantity. The available quantity is: {row[1]}")

                    continue

                elif d == 0:

                    continue

                elif d <= row[1] and d > 0:

                    e = c * d

                    break

        if ho ==1:

            break

        while True:

            l = input("Enter your payment method: (1 = cash, 2 = card, 3 = Debt, 4 = transfer , 0 => back) ")

            if check_3(l) == False:

                continue

            if l == "0":

                break

            if l!='0' and l!='3':

                cr.execute("INSERT INTO bills (name_product, quantity, price, total, pyment_method) VALUES (%s, %s, %s, %s, %s)", (b, d, c, e, l))

                cr.execute("UPDATE products SET quantity_product = quantity_product - %s WHERE name_product = %s", (d, b))

                db.commit()

                print("Added successfully.")

                db.commit()

                return

            if l == "3":

                while True:

                    cr.execute("SELECT id, customer_name FROM customers")

                    v = cr.fetchall()

                    z=[]

                    for row in v:

                        print(f"{row[0]} => {row[1]}")


                        z.append(row[0])


                    a = input("Enter the creditor's number if it exists. If it doesn't exist, enter 0 to add it. (# => back): ")

                    if check(a) == '#':

                        break

                    elif check(a) in z:

                        print("Added successfully.")

                        db.commit()

                        return

                    elif check(a) not in z and check(a) != '0':

                        print("The creditor does not exist.")

                        continue

                    elif check(a)==False:

                        continue

                    elif check(a) == '0':

                        while True:

                            g = input("Enter the creditor's name: (0 => back) ").strip().lower()

                            if g=="":

                                print("The name cannot be empty.")

                                continue

                            if g=='0':

                                break

                            cr.execute("SELECT customer_name FROM customers WHERE customer_name = %s", (g,))

                            f = cr.fetchone()

                            if f is None:

                                cr.execute("INSERT INTO customers (customer_name, total_debt, total_remaining) VALUES (%s, %s,%s)", (g, e, e))

                            elif f is not None:

                                cr.execute("UPDATE customers SET total_debt = total_debt + %s, total_remaining = total_remaining + %s WHERE customer_name = %s", (e, e, g))

                            cr.execute("SELECT id FROM customers WHERE customer_name = %s", (g,))

                            for row in cr.fetchall():
                                
                                a = row[0]

                            cr.execute("INSERT INTO invoices (customer_id ,name_product, purchased_quantity, price_product, total_invoice) VALUES (%s,%s, %s, %s, %s)", (a, b, d, c, e))
                            
                            print("Added successfully.")

                            db.commit()

                            return
                            # cr.execute("INSERT INTO customers ")

                    else:

                        cr.execute("INSERT INTO invoices (customer_id ,name_product, purchased_quantity, price_product, total_invoice) VALUES (%s,%s, %s, %s, %s)", (a, b, d, c, e))

                        print("Added successfully.")

                        db.commit()

                        return

        if g == "0":

            continue

def INSERT_2(cr, db):

    step = 1

    while True:

        h=1

        x='10'

        if step == 1:

            b = input("Enter product name: (0=> Exit) ")

            if b == "":

                print("The name cannot be empty.")

                continue

            if b == "0":

                step = 0

                break

            else:

                step = 2

        elif step == 2:

            c = input("Enter product price: (0=> back) :  ")

            if check_2(c) == False:

                continue

            elif check_2(c) == True:

                step = 3

            elif check(c) == '0':

                step = 1

        elif step == 3:

            j = input("Enter product selling price: (0=> back) :  ")

            if check_2(j) == False:

                continue

            elif check_2(j) == True:

                step = 4

            elif check(j) == '0':

                step = 2

        elif step == 4:

            d = input("Enter product quantity: (0=> back) : ")

            if check_2(d) == False:

                continue

            elif check_2(d) == True:

                print("Added successfully.")

                step = 5

            elif check(d) == '0':

                step = 3

        elif step==5:

            cr.execute("SELECT name_product, price_product FROM products WHERE name_product = (%s)", (b,))

            row = cr.fetchone()

            if row is None:

                cr.execute("INSERT INTO products (name_product, price_product, selling_price, quantity_product) VALUES (%s, %s, %s, %s)", (b, c, j, d))

        
            elif  row[0] != None and row[1] != c:

                x=input("""This product already exists.
[1] Enter a new name for this product.
[0] Update the existing product's price and add this quantity to stock.""")
                
                if x == "1":

                    h=0

                elif x == "0":

                    cr.execute("UPDATE products SET quantity_product = quantity_product + %s WHERE name_product = %s", (d, b))

                    cr.execute("UPDATE products SET price_product = %s WHERE name_product = %s", (c, b))


            elif row[0] != None and row[1] == c:

                cr.execute("UPDATE products SET quantity_product = quantity_product + %s WHERE name_product = %s", (d, b))

            if x !='1':

                db.commit()

                print("The product has been added successfully.")

                h=0

        if h==0:

            step = 1

            continue

        if step == 0:

            break
def SHOW(cr):

    while True:

        u = input("""🔍 Select the data you want to display:
    [1] Product List
    [2] Invoices
    [3] Creditors
    [4] Debt Details
    [0] Back: """)
        
        if check_4(u) == False:

            continue

        else : 

            break


    
    if check_4(u) == '0':

        return
    
    if check_4(u) == '1':
    
        cr.execute("SELECT id, name_product, price_product, quantity_product, date_created FROM products")

        for row in cr.fetchall():

            print(f"id: {row[0]}, name_product :{row[1]}, price_product :{row[2]}, quantity_product : {row[3]}, date_created: {row[4]}")

    elif check_4(u) =='2':

        cr.execute("SELECT id, name_product, quantity, price, total, pyment_method, date_created FROM bills")

        for row in cr.fetchall():

            print(f"id: {row[0]} / product: {row[1]} / quantity: {row[2]} / price: {row[3]} / total: {row[4]} / payment_method: {row[5]} / date_created: {row[6]}")


    elif check_4(u) == '3':

        cr.execute("SELECT id, customer_name, total_debt, total_paid, total_remaining, date_created FROM customers")

        for row in cr.fetchall():

            print(f"id: {row[0]} / creditor: {row[1]} / total_debt: {row[2]} / total_paid: {row[3]} / total_remaining: {row[4]} / date_created: {row[5]}")

    elif check_4(u) == '4':

        cr.execute("SELECT i.id, c.customer_name, i.name_product, i.price_product, i.date_invoice, i.purchased_quantity, i.total_invoice  FROM invoices i JOIN customers c ON i.customer_id = c.id")

        for row in cr.fetchall():

            print(f"id: {row[0]} / customer: {row[1]} / product: {row[2]} / price: {row[3]} / date_invoice: {row[4]} / quantity: {row[5]} / total: {row[6]}")


def UPDATE(cr, db):

    while True:

        j=1

        how = input("✏️ Enter the number of the product you want to update: \n(1️⃣ => name_product, 2️⃣ => price_product, 3️⃣ => selling_price, 4️⃣ => quantity_product, 0️⃣ => back) : ")

        if check_4(how) == '0':

            break

        elif check_4(how) == False:

            continue

        if check_4(how) in ['1', '2', '3', '4']:

            cr.execute("SELECT id, name_product, price_product, selling_price, quantity_product, date_created FROM products")

            available_ids = []
            
            print("\n📦 --- Available Products --- 📦")

            for row in cr.fetchall():

                print(f"🆔 {row[0]} | 🏷️ {row[1]} | 💰 {row[2]} | 💵 {row[3]} | 📦 {row[4]}")

                available_ids.append(row[0]) 

            print("✨--------------------------✨\n")

            while True:

                product_id = input("🔎 Enter the id of the product you want to update: (0 => back) ")

                if check_2(product_id) == '0':

                    break

                elif check_2(product_id) == False:

                    continue

                elif check_2(product_id) == True:

                    product_id = int(product_id)

                if product_id in available_ids:

                    if check_4(how) == '1':
                            
                        while True:

                            cr.execute("SELECT name_product FROM products WHERE id = %s", (product_id,))

                            r= cr.fetchone()

                            a = input("🏷️ Enter the new name of the product: (0 => back)").strip()

                            if a == "0":

                                j=0

                                break

                            elif a == "":

                                print("⚠️ Name cannot be empty.")

                                continue

                            elif a == r[0]:

                                print("⚠️ This name already exists.")

                                continue

                            else:

                                cr.execute("UPDATE products SET name_product = %s WHERE id = %s", (a, product_id))

                                break

                    elif check_4(how) == '2':

                        while True:

                            cr.execute("SELECT price_product FROM products WHERE id = %s", (product_id,))

                            r= cr.fetchone()

                            a = input("💰 Enter the new price of the product: (0 => back) ")

                            if check_2(a) == '0':

                                j=0

                                break

                            elif check_2(a) == False:

                                continue

                            elif a == r[0]:

                                print("⚠️ This price already exists.")

                                continue

                            elif check_2(a) == True:

                                a = int(a)

                                cr.execute("UPDATE products SET price_product = %s WHERE id = %s", (a, product_id))

                                break

                    elif check_4(how) == '3':

                        cr.execute("SELECT selling_price FROM products WHERE id = %s", (product_id,))

                        r= cr.fetchone()

                        a = input("💵 Enter the new selling_price of the product: (0 => back) ")

                        if check_2(a) == '0':

                            j=0

                            break

                        elif check_2(a) == False:

                            continue

                        elif a == r[0]:

                            print("⚠️ This selling_price already exists.")

                            continue

                        elif check_2(a) == True:

                            a = int(a)

                            cr.execute("UPDATE products SET selling_price = %s WHERE id = %s", (a, product_id))

                            break

                    elif check_4(how) == '4':

                        cr.execute("SELECT quantity_product FROM products WHERE id = %s", (product_id,))

                        r= cr.fetchone()

                        a = input("📦 Enter the new quantity of the product: (0 => back): ")

                        if check(a) == '0':

                            j=0

                            break
                        
                        elif check(a) == False:

                            continue

                        elif a == r[0]:

                            print("⚠️ This quantity already exists.")

                            continue

                        elif check(a) == True:

                            a = int(a)

                            cr.execute("UPDATE products SET quantity_product = %s WHERE id = %s", (a, product_id))

                            break

                    db.commit()
                    
                    print("✅ The product has been updated successfully! 🎉")

                else:

                    print("❌ Error: The entered ID does not exist in the database.")

            if j==0:

                continue
def Debts(cr, db):

    while True:

        o=1

        q=1

        m=1

        u=1

        cr.execute("SELECT id, customer_name, total_debt, total_paid, total_remaining, date_created FROM customers")

        for row in cr.fetchall():

            print(f"id: {row[0]} / creditor: {row[1]} / total_debt: {row[2]} / total_paid: {row[3]} / total_remaining: {row[4]} / date_created: {row[5]}")

        what = input("Show more details: (1 => yes, 2 => no 0 => back) : ")

        if check_6(what) == "0":

            break

        elif check_6(what) == False:

            continue

        if check_6(what) == "1":

            print("1=> Show requests for a specific person\n2=> Show requests for all creditors")

            while True:

                go= input("enter your choice:( 0=> Exit) :")

                if check_6(go) == "0":

                    return
                
                elif check_6(go) == False:

                    continue

                elif check_6(go) == '1' or '2':

                    break 

            if check_6(go) == "1":

                h=[]

                cr.execute("SELECT id, customer_name FROM customers")

                for row in cr.fetchall():

                    print(f"id: {row[0]} / creditor: {row[1]}")

                    h.append(row[0])

                i= int(input("Enter the creditor's id:(0 => Exit) "))

                if i == 0:

                    return

                if i not in h:

                    print("❌ Error: The entered ID does not exist in the database.")

                    continue

                cr.execute("SELECT i.id, c.customer_name, i.name_product, i.date_invoice, i.price_product,  i.purchased_quantity, i.total_invoice  FROM invoices i INNER JOIN customers c ON c.id = i.customer_id WHERE c.id = %s", (i,))

                for row in cr.fetchall():

                    print(f"id number: {row[0]} / creditor: {row[1]} / name_product: {row[2]} / date_invoice: {row[3]} / price_product: {row[4]} / purchased_quantity: {row[5]} / total_invoice: {row[6]}")


            elif check_6(go) == "2":

                cr.execute("SELECT i.id, c.customer_name, i.name_product, i.date_invoice, i.price_product,  i.purchased_quantity, i.total_invoice  FROM invoices i INNER JOIN customers c ON c.id = i.customer_id ")

                for row in cr.fetchall():

                    print(f"id: {row[0]} / creditor: {row[1]} / name_product: {row[2]} / date_invoice: {row[3]} / price_product: {row[4]} / purchased_quantity: {row[5]} / total_invoice: {row[6]}")
        
        while True:

            how = input("Do you want to close someone's account? (1 => yes/2 => no 0 => back) ")

            if check_6(how) == "0":

                o=0

                break

            elif check_6(how) == False:

                continue

            g=0

            if check_6(how) == "1":

                cr.execute("SELECT id, customer_name, total_debt, total_paid, total_remaining FROM customers WHERE total_debt > 0")

                for row in cr.fetchall():

                    print(f", id: {row[0]}, creditor: {row[1]}, total_debt: {row[2]}, total_paid: {row[3]}, total_remaining: {row[4]}")

                while True:
                        
                    a = input("Enter the creditor's name: (0 => back) ")

                    if a == '0':

                        m=0

                        break

                    cr.execute("SELECT id, total_remaining FROM customers WHERE customer_name = %s", (a,))

                    for row in cr.fetchall():

                        if row[1]>0:

                            if g==0:

                                print("This person owes money; the debt cannot be forgiven until it is paid.")

                                g=1

                        elif row[1] == 0:

                            cr.execute("DELETE FROM customers WHERE id = %s", (row[0],))

                            print("The debt has been forgiven successfully. ✅")

                            return 

                    while True:

                        what = input("Do you wish to pay a debt to a debtor??? (1 => yes/2 => no 0 => back) ")

                        if check_6(what) == '0':

                            q=0

                            break

                        elif check_6(what) == False:

                            continue

                        if check_6(what) == "1":   

                            while True:

                                cr.execute("SELECT id, customer_name, total_debt, total_paid, total_remaining FROM customers WHERE total_debt > 0")

                                for row in cr.fetchall():

                                    print(f"id: {row[0]}, creditor: {row[1]}, total_debt: {row[2]}, total_paid: {row[3]}, total_remaining: {row[4]}")

                                a = input("Enter the id of the creditor's : ")

                                if check_2(a)==False:

                                    continue

                                elif check_2(a)==True:

                                    int(a)

                                elif check_2(a) == '0':

                                    break

                                while True:

                                    cr.execute("SELECT id, customer_name, total_debt, total_paid, total_remaining FROM customers WHERE id = %s", (a,))

                                    for row in cr.fetchall():

                                        print(f"id: {row[0]}, creditor: {row[1]}, total_debt: {row[2]}, total_paid: {row[3]}, total_remaining: {row[4]}")

                                    b = input("Enter the amount you want to add: (enter= all):(0 => back) ")

                                    if check_7(b) == "0":

                                        break

                                    if check_7(b)==False:

                                        continue

                                    if check_7(b) == "":

                                        b = row[4]

                                    if check_7(b) > row[4]:

                                        print("If the amount you entered is greater than the total debt, only the total debt will be taken and the remainder will be left.")

                                        b = row[4]

                                    if row[4] < 1:

                                        print("This customer has no debts.")

                                    cr.execute("UPDATE customers SET total_remaining = total_debt - %s WHERE id = %s", (b, a))

                                    cr.execute("UPDATE customers SET total_paid = total_paid + %s WHERE id = %s", (b, a))

                                    # for row in cr.fetchall():

                                    db.commit()

                                    print("Done.")

                                    return

            elif check_6(how) == "2":

                while True:

                    what = input("Do you want to add an amount to one of the debtors?? (1 => yes/0 => Exit) ")

                    if check_6(what) == '0':

                        return
                    
                    elif check_6(what)== False:

                        continue

                    elif check_6(what) == "1":   

                        while True:

                            cr.execute("SELECT id, customer_name, total_debt, total_paid, total_remaining FROM customers WHERE total_remaining > 0")

                            for row in cr.fetchall():

                                print(f"id_creditor: {row[0]} / total_invoice: {row[1]}")

                            a = input("Enter the creditor's id: (0 => back) ) ")

                            if check_2(a) == False:

                                continue

                            elif check_2(a)==True:

                                int(a)

                            if check_2(a) == "0":

                                u=0

                                break

                            cr.execute("SELECT id, customer_name, total_debt, total_paid, total_remaining  FROM customers WHERE id = %s", (a,))

                            for row in cr.fetchall():

                                print(f"id_creditor: {row[0]}, / creditor: {row[1]} / total_debt: {row[2]} / total_paid: {row[3]} / total_remaining: {row[4]}")

                                n = row[4]

                            while True:

                                b = input("Enter the amount you want to add: (enter= all ) (0 => back) ")

                                if check_7== False:

                                    print("Enter the numbers")

                                    continue
                                
                                else: 

                                    break

                            if check_7(b) == "0":

                                continue

                            if check(b) == "":

                                print(n)

                                b = int(n)


                            cr.execute("UPDATE customers SET total_remaining = total_debt - %s WHERE id = %s", (b, a))

                            cr.execute("UPDATE customers SET total_paid = total_paid + %s WHERE id = %s", (b, a))

                            db.commit()

                            print("Done.")

                            return

                if u==0:

                    continue

        if o==0:

            continue

            if m==0:

                continue

                if q==0:

                    continue

                

def Delete(cr, db):

    while True:

        k= input("What do you want to delete? (1 => delete a creditor, 2 => delete a product, 3 => delete bill 0 => Exit) ").strip()

        if check_8(k) == "0":

            break

        if check_8(k)==False:

            continue

        elif check_8(k) == "1":

            while True:

                print(" 1 => Delete a specific customer 2 => all customers, 3 => day_customers, 4 => week_customers, 5 => month_customers," \
                " 0 => back)")

                y= input("Which customers do you want to delete? (0 => back) ")

                if check_8(y) == "0":

                    break

                elif check_8(y)==False:

                    continue

                if check_8(y) == "1":

                    cr.execute("SELECT id, customer_name FROM customers")

                    for row in cr.fetchall():

                        print(f"id: {row[0]} / creditor: {row[1]}")

                    while True:

                        a = input("Enter the creditor's id: (0 => back) ")

                        if check_2(a)==False:

                            continue

                        elif check_2==True:

                            int(a)

                            break

                    if check_2(a) == "0":

                        continue

                    cr.execute("SELECT id, customer_name, total_remaining FROM customers WHERE id = %s", (a,))

                    for row in cr.fetchall():

                        if row[2] > 0:

                            while True:

                                u= input("This person owes money; the debt cannot be forgiven until it is paid. Is it certain that all of his debts will be erased? (1 => yes/2 => no) ")

                                if check_9(u)==False:

                                    continue

                                else:

                                    break

                            if check_9(u) == "1":

                                cr.execute("DELETE FROM customers WHERE id = %s", (a,))

                                db.commit()

                            elif check_9(u) == "2":

                                print("The deletion process has been canceled.")

                        elif row[2] == 0:

                            cr.execute("DELETE FROM customers WHERE id = %s", (a,))

                            db.commit()

                elif y == "2":

                    cr.execute("SELECT id, customer_name, total_remaining FROM customers")

                    for row in cr.fetchall():

                        print(f"id: {row[0]} / creditor: {row[1]} / total_remaining: {row[2]}")

                    cr.execute("SELECT count(*) FROM customers WHERE total_remaining > 0")

                    c= cr.fetchone()[0]

                    if c > 0:

                        while True:

                            u= input("This person owes money; the debt cannot be forgiven until it is paid. Is it certain that all of his debts will be erased? (1 => yes/2 => no) ")

                            if check_9(u)==False:

                                continue
                            
                            else:

                                break

                        if check_9(u) == "1":

                            cr.execute("DELETE FROM customers")

                            db.commit()

                        elif check_9(u) == "2":

                            print("The deletion process has been canceled.")

                    elif c == 0:

                        while True:

                            r= input("Are you sure you want to delete all customers? (1 => yes/2 => no) ")

                            if check_9==False:

                                continue

                            else:

                                break

                        if check_9(r) == "1":

                            cr.execute("DELETE FROM customers")

                            db.commit()

                        elif check_9(r) == "2":

                            print("The deletion process has been canceled.")

                elif y == "3":

                    cr.execute("SELECT id, customer_name, total_remaining FROM customers WHERE date_created = CURDATE()")

                    for row in cr.fetchall():

                        print(f"id: {row[0]} / creditor: {row[1]} / total_remaining: {row[2]}")

                    cr.execute("SELECT count(*) FROM customers WHERE date_created = CURDATE() AND total_remaining > 0")

                    c= cr.fetchone()[0]

                    if c > 0:

                        while True:

                            u= input("This person owes money; the debt cannot be forgiven until it is paid. Is it certain that all of his debts will be erased? (1 => yes/2 => no) ")

                            if check_9(u)==False:

                                continue

                            else:

                                break

                        if check_9(u) == "1":

                            cr.execute("DELETE FROM customers WHERE date_created = CURDATE()")

                            db.commit()

                        elif check_9(u) == "2":

                            print("The deletion process has been canceled.")

                    elif c == 0:

                        while True:

                            r= input("Are you sure you want to delete all customers created today? (1 => yes/2 => no) ")

                            if check_9(r)==False:

                                continue

                            else :

                                break

                        if check_9(r) == "1":

                            cr.execute("DELETE FROM customers WHERE date_created = CURDATE()")

                            db.commit()

                        elif check_9(r) == "2":

                            print("The deletion process has been canceled.")


                elif y == "4":

                    cr.execute("SELECT id, customer_name, total_remaining FROM customers WHERE yearweek(date_created) = yearweek(curdate())")

                    for row in cr.fetchall():

                        print(f"id: {row[0]} / creditor: {row[1]} / total_remaining: {row[2]}")

                    cr.execute("SELECT count(*) FROM customers WHERE yearweek(date_created) = yearweek(curdate()) AND total_remaining > 0")

                    c= cr.fetchone()[0]

                    if c > 0:

                        while True:

                            u= input("This person owes money; the debt cannot be forgiven until it is paid. Is it certain that all of his debts will be erased? (1 => yes/2 => no) ")

                            if check_9==False:

                                continue

                            else:

                                break

                        if check_9(u) == "1":

                            cr.execute("DELETE FROM customers WHERE yearweek(date_created) = yearweek(curdate())")

                            db.commit()

                        elif check_9(u) == "2":

                            print("The deletion process has been canceled.")


                    elif c == 0:

                        while True:

                            r= input("Are you sure you want to delete all customers created this week? (1 => yes/2 => no) ")

                            if check_9(r)==False:

                                continue

                            else:

                                break

                        if check_9(r) == "1":

                            cr.execute("DELETE FROM customers WHERE yearweek(date_created) = yearweek(curdate())")

                            db.commit()

                        elif check_9(r) == "2":

                            print("The deletion process has been canceled.")


                elif y == "5":

                    cr.execute("SELECT id, customer_name, total_remaining FROM customers WHERE month(date_created) = month(curdate()) AND year(date_created) = year(curdate())")

                    for row in cr.fetchall():

                        print(f"id: {row[0]} / creditor: {row[1]} / total_remaining: {row[2]}")

                    cr.execute("SELECT count(*) FROM customers WHERE month(date_created) = month(curdate()) AND year(date_created) = year(curdate()) AND total_remaining > 0")

                    c= cr.fetchone()[0]

                    if c > 0:

                        while True:

                            u= input("This person owes money; the debt cannot be forgiven until it is paid. Is it certain that all of his debts will be erased? (1 => yes/2 => no) ")

                            if check_9(u)==False:

                                continue
                            
                            else:

                                break

                        if check_9(u) == "1":

                            cr.execute("DELETE FROM customers WHERE month(date_created) = month(curdate()) AND year(date_created) = year(curdate())")

                            db.commit()

                        elif check_9(u) == "2":

                            print("The deletion process has been canceled.")


                    elif c == 0:

                        while True:

                            r= input("Are you sure you want to delete all customers created this month? (1 => yes/2 => no) ")

                            if check_9(r)==False:

                                continue

                            else:

                                break

                        if check_9(r) == "1":

                            cr.execute("DELETE FROM customers WHERE month(date_created) = month(curdate()) AND year(date_created) = year(curdate())")

                            db.commit()

        elif k == "2":

            while True:

                r= input("Which products do you want to limit? ( , 1 => Delete a specific product 2 => all products, 3 => day_products, 4 => week_products, 5 => month_products , 0 => back) ")

                if check_5(r) == "0":

                    break

                elif check_5(r)==False:

                    False

                if check_5(r) == "1":

                    cr.execute("SELECT id, name_product, price_product, quantity_product, date_created FROM products")

                    for row in cr.fetchall():

                        print(f"id: {row[0]} / product: {row[1]} / price: {row[2]} / quantity: {row[3]} / date_created: {row[4]}")

                    while True:

                        a = input("Enter the product's id: (0 => back) ")

                        if check_2(a)==False:

                            continue

                        elif check_2(a)==True:

                            int(a)

                            break

                    if check_2(a) == "0":

                        continue

                    while True:

                        u=input("Are you sure you want to delete this product? (1 => yes/2 => no) ")

                        if check_9(u)==False:

                            continue

                        else:

                            break

                    if check_9(u)== "1":

                        cr.execute("DELETE FROM products WHERE id = %s", (a,))

                        db.commit()

                    elif check_9(u) == "2":

                        print("The deletion process has been canceled.")

                elif check_5(r) == "2":

                    while True:

                        t= input("Are you sure you want to delete all products? (1 => yes/2 => no) ")

                        if check_9(t)==False:

                            continue

                        else:

                            break

                    if check_9(t) == "1":

                        cr.execute("DELETE FROM products")

                        db.commit()

                    elif check_9(t) == "2":

                        print("The deletion process has been canceled.")

                elif check_5(r) == "3":

                    cr.execute("SELECT id, name_product, price_product, quantity_product, date_created FROM products WHERE date_created = CURDATE()")

                    for row in cr.fetchall():

                        print(f"id: {row[0]} / product: {row[1]} / price: {row[2]} / quantity: {row[3]} / date_created: {row[4]}")

                    while True:

                        t = input("Are you sure you want to delete all products created today? (1 => yes/2 => no) ")

                        if check_9(t)== False:

                            continue

                        else:

                            break

                    if check_9(t) == "1":

                        cr.execute("DELETE FROM products WHERE date_created = CURDATE()")

                        db.commit()
                    
                    elif check_9(t) == "2":

                        print("The deletion process has been canceled.")


                elif check_5(r) == "4":

                    cr.execute("SELECT id, name_product, price_product, quantity_product, date_created FROM products WHERE yearweek(date_created) = yearweek(curdate())")

                    for row in cr.fetchall():

                        print(f"id: {row[0]} / product: {row[1]} / price: {row[2]} / quantity: {row[3]} / date_created: {row[4]}")

                    while True:

                        t = input("Are you sure you want to delete all products created this week? (1 => yes/2 => no) ")

                        if check_9(t)==False:

                            continue

                        else:

                            break

                    if check_9(t) == "1":

                        cr.execute("DELETE FROM products WHERE yearweek(date_created) = yearweek(curdate())")

                        db.commit()

                    elif check_9(t) == "2":

                        print("The deletion process has been canceled.")


                elif check_5(r) == "5":

                    cr.execute("SELECT id, name_product, price_product, quantity_product, date_created FROM products WHERE month(date_created) = month(curdate()) AND year(date_created) = year(curdate())")

                    for row in cr.fetchall():

                        print(f"id: {row[0]} / product: {row[1]} / price: {row[2]} / quantity: {row[3]} / date_created: {row[4]}")

                    while True:

                        t = input("Are you sure you want to delete all products created this month? (1 => yes/2 => no) ")

                        if check_9(t)==False:

                            continue

                        else:

                            break

                    if check_9(t) == "1":

                        cr.execute("DELETE FROM products WHERE month(date_created) = month(curdate()) AND year(date_created) = year(curdate())")

                        db.commit()
                    
                    elif check_9(t) == "2":

                        print("The deletion process has been canceled.")


        elif k == "3":

            while True:

                r= input("Which bills do you want to limit? ( , 1 => Delete a specific bill 2 => all bills, 3 => day_bills, 4 => week_bills, 5 => month_bills, 0 => back) ")

                if check_5==False:

                    continue

                else:

                    break

            if check_5(r) == "0":

                continue

            if r == "1":

                cr.execute("SELECT * FROM bills")

                for row in cr.fetchall():

                    print(f"id: {row[0]} / name_product: {row[1]} / quantity: {row[2]} / price: {row[3]} / total: {row[4]} / payment_method: {row[5]}")

                while True:

                    a = input("Enter the bill's id: ")

                    if check_2(a)==False:

                        continue

                    elif check_2==True:

                        int(a)

                        break

                while True:

                    msg = input(f"""
    This bill will be deleted. What would you like to do with the items?
    [1] Return items to stock (Items are in good condition).
    [2] Mark as damaged/waste (Do not return to stock).
    [0] Cancel deletion.
    """)
                    
                    if check_6(msg)==False:

                        continue

                    else:

                        break
                    
                if check_6(msg) == "0":

                    print("The deletion process has been canceled.")


                if check_6(msg)=="1":

                    cr.execute("SELECT quantity, name_product FROM bills WHERE id = %s", (a,))

                    for row in cr.fetchall():

                        cr.execute("UPDATE products SET quantity_product = quantity_product + %s WHERE name_product = %s", (int(row[0]), row[1]))
                    
                    while True:

                        u=input("Are you sure you want to return the items to stock? (1 => yes/2 => no) ")

                        if check_9(u)==False:

                            continue

                        else:

                            break


                    if check_9(u)=='1':

                        cr.execute("DELETE FROM bills WHERE id = %s", (a,))

                        db.commit()

                    elif check_9(u)=='2':

                        print("The deletion process has been canceled.")


                elif check_6(msg)=="2":

                    while True:

                        u=input("Are you sure you want to mark the items as damaged/waste? (1 => yes/2 => no) ")

                        if check_9(u)==False:

                            continue

                        else:

                            break

                    if check_9(u)=='1':

                        cr.execute("DELETE FROM bills WHERE id = %s", (a,))

                        db.commit()

                    elif check_9(u)=='2':

                        print("The deletion process has been canceled.")


            elif check_5(r) == "2":

                while True:

                    t= input("Are you sure you want to delete all bills? (1 => yes/2 => no) ")

                    if check_9(t)==False:

                        continue

                    else:

                        break

                if check_9(t)=='0':

                    print("The deletion process has been canceled.")


                if check_9(t) == "1":

                    cr.execute("DELETE FROM bills")

                    db.commit()


                elif check_9(t) == "2":

                    print("The deletion process has been canceled.")


            elif check_5(r) == "3":

                cr.execute("SELECT * FROM bills WHERE date_created = CURDATE()")

                for row in cr.fetchall():

                    print(f"id: {row[0]} / name_product: {row[1]} / quantity: {row[2]} / price: {row[3]} / total: {row[4]} / payment_method: {row[5]}")

                while True:

                    t = input("Are you sure you want to delete all bills created today? (1 => yes/2 => no) ")

                    if check_9(t)==False:

                        continue

                    else:

                        break

                if check_9(t) == "1":

                    cr.execute("DELETE FROM bills WHERE date_created = CURDATE()")

                    db.commit()
                
                elif check_9(t) == "2":

                    print("The deletion process has been canceled.")


            elif check_5(r) == "4":

                cr.execute("SELECT * FROM bills WHERE yearweek(date_created) = yearweek(curdate())")

                for row in cr.fetchall():

                    print(f"id: {row[0]} / name_product: {row[1]} / quantity: {row[2]} / price: {row[3]} / total: {row[4]} / payment_method: {row[5]}")

                while True:

                    t = input("Are you sure you want to delete all bills created this week? (1 => yes/2 => no) ")

                    if check_9(t)==False:

                        continue

                    else: 
                        
                        break

                if check_9(t) == "1":

                    cr.execute("DELETE FROM bills WHERE yearweek(date_created) = yearweek(curdate())")

                    db.commit()
                
                elif check_9(t) == "2":

                    print("The deletion process has been canceled.")


            elif check_9(r) == "5":

                cr.execute("SELECT * FROM bills WHERE month(date_created) = month(curdate()) AND year(date_created) = year(curdate())")

                for row in cr.fetchall():

                    print(f"id: {row[0]} / name_product: {row[1]} / quantity: {row[2]} / price: {row[3]} / total: {row[4]} / payment_method: {row[5]}")

                while True:

                    t = input("Are you sure you want to delete all bills created this month? (1 => yes/2 => no) ")

                    if check_9(r)==False:

                        continue

                    else:

                        break

                if check_9(t) == "1":

                    cr.execute("DELETE FROM bills WHERE month(date_created) = month(curdate()) AND year(date_created) = year(curdate())")

                    db.commit()
                
                elif check_9(t) == "2":

                    print("The deletion process has been canceled.")


def show_total_sales(cr):

    while True:

        g = input("Statistics for any period (1 => all, 2 => today, 3 => this week, 4 => this month, 0 => Exit) ")

        if check_4(g) == "0":

            return

        elif check_4(g)==False:

            continue

        if check_4(g) == "1":

            cr.execute("SELECT SUM(b.total), SUM(b.quantity * p.price_product) - SUM(b.total)  FROM bills b JOIN products p ON b.name_product = p.name_product")

            total_sales = cr.fetchone()

            if total_sales:
                 
                print(f"Total profit: {total_sales[0]} / Net profit: {total_sales[1]}")

        elif check_4(g) == "2":

            cr.execute("SELECT SUM(b.total), SUM(b.total) -SUM(b.quantity * p.price_product)  FROM bills b JOIN products p ON b.name_product = p.name_product WHERE b.date_created = CURDATE()")

            total_sales = cr.fetchone()

            if total_sales:
                 
                print(f"Total profit: {total_sales[0]} / Net profit: {total_sales[1]}")

        elif check_4(g) == "3":

            cr.execute("SELECT SUM(b.total), SUM(b.quantity * p.price_product) - SUM(b.total)  FROM bills b JOIN products p ON b.name_product = p.name_product WHERE yearweek(b.date_created) = yearweek(curdate())")

            total_sales = cr.fetchone()

            if total_sales:
                 
                print(f"Total profit: {total_sales[0]} / Net profit: {total_sales[1]}")

        elif check_4(g) == "4":

            cr.execute("SELECT SUM(b.total), SUM(b.quantity * p.price_product) - SUM(b.total)  FROM bills b JOIN products p ON b.name_product = p.name_product WHERE month(b.date_created) = month(curdate()) AND year(b.date_created) = year(curdate())")

            total_sales = cr.fetchone()

            if total_sales:
                 
                print(f"Total profit: {total_sales[0]} / Net profit: {total_sales[1]}")

def show_best_selling_products(cr):

    cr.execute("SELECT name_product, SUM(quantity) AS total_quantity FROM bills GROUP BY name_product ORDER BY total_quantity DESC limit 5")

    best_selling_products = cr.fetchall()

    for row in best_selling_products:

        print(f"Product: {row[0]} / Total quantity sold: {row[1]}")

def show_total_remaining_debts(cr):

    cr.execute("SELECT IFNULL(SUM(total_remaining), 0) FROM customers")

    total_remaining_debts = cr.fetchone()[0]

    print(f"Total remaining debts: {total_remaining_debts}")

def show_products_near_completion(cr):

    cr.execute("SELECT name_product, quantity_product FROM products WHERE quantity_product <= 5")

    products_near_completion = cr.fetchall()

    for row in products_near_completion:

        if row[1] == 0:

            print(f"Product: {row[0]} / Remaining quantity: 0")

        elif row[1] > 0:

            print(f"Product: {row[0]} / Remaining quantity: {row[1]}")

def show_clock_and_day_best(cr):

    cr.execute("SELECT HOUR(date_created) AS hour, DAYNAME(date_created) AS day, SUM(quantity) AS count FROM bills GROUP BY hour, day ORDER BY count DESC")

    most_active_times = cr.fetchall()

    for row in most_active_times:

        print(f"Hour: {row[0]} / Day: {row[1]} / Total quantity sold: {row[2]}")


def show_statistics(cr):

    while True:

        how= input("What stats would you like to see? (1 => Sales / 2 => Best selling products 3 => total remaining debts / 4 => Products nearing completion / 5 => Most active times / 0 => Exit ) ")

        if check_5(how) == False:
            
            continue

        if check_5(how) == "0":

            return

        if check_5(how) == "1":

            show_total_sales(cr)

        elif check_5(how) == "2":

            show_best_selling_products(cr)

        elif check_5(how) == "3":

            show_total_remaining_debts(cr)

        elif check_5(how) == "4":

            show_products_near_completion(cr)

        elif check_5(how) == "5":

            show_clock_and_day_best(cr)