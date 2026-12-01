#Mahra Al-Malki 202502285
#Noora Al-Kaabi 
#Shahad Al-Marri 202500978
def menu():
    menu_text = '''--- Retail Inventory and Sales System ---
1. Add New Product
2. Record a Sale
3. Restock Product
4. Delete Discontinued Product
5. Search Products by Supplier
6. Search Products Below Stock Threshold
7. Display Sales Report by Date
8. Calculate Total Revenue per Product
9. Display Top-Selling Products
10. Save and Exit'''
    print(menu_text)
    try:
        choice= int(input('Enter your choice (1-10): '))
    except ValueError:
        choice= 0

    while choice !=10:
        if choice == 1: 
            add_new_product()
        elif choice==2:
            record_sale()
        elif choice==3:
            restock_product()
        elif choice==4:
            delete_discontinued_product()
        elif choice==5:
            search_products_by_supplier()
        elif choice==6:
            search_low_stock()
        elif choice==7:
            display_sales_report_by_date()
        elif choice==8:
            calculate_total_revenue_per_product()
        elif choice==9:
            display_top_selling_product()
        elif choice==10:
            save_and_exit()
    save_and_exit()

def add_new_product():
    f=open('products.txt','r')
    line = f.readline()
    product_ids =[]
    while line!='':
        parts= line.strip().split(',')
        product_ids.append(parts[0])
        line =f.readline() 
    f.close()

    f= open('suppliers.txt','r') 
    line=f.readline() 
    supplier_ids=[]
    while line!='':
        parts = line.strip().split(',')
        supplier_ids.append(parts[0])
        line= f.readline()
    f.close()
    cancelled=False
    new_product_id=input('Enter Product ID:')
    while new_product_id in product_ids and new_product_id!='':
        print(f"Error: Product ID  '{new_product_id}' already exists. Please enter a unique ID.")
        new_product_id=input('Enter Product ID:') 
    if new_product_id =='':
        cancelled=True
        
    if not cancelled:
        new_product_name=input('Enter Product Name:') 
        if new_product_name== '':
            cancelled=True 
    if not cancelled:
        new_price=input('Enter Price:')
        while new_price != '' and (float(new_price)<= 0):
            print('Error: Price must be greater than 0.')
            new_price=input('Enter Price:')
        if new_price =='': 
            cancelled =True 
        else:
            new_price=float(new_price)
    if not cancelled:
        new_stock_quantity=input('Enter Stock Quantity:')
        
        while new_stock_quantity!= '' and int(new_stock_quantity) < 0:
            print('Error: Stock quantity must be 0 or more.')
            new_stock_quantity=input('Enter Stock Quantity:')
        if new_stock_quantity =='':
            cancelled= True
            
        else:
            new_stock_quantity=int(new_stock_quantity)

    if not cancelled:
        
        new_supplier_id=input('Enter Supplier ID:')
        while new_supplier_id not in supplier_ids and new_supplier_id != '':
            print(f"Error: Supplier ID '{new_supplier_id}' is not found. Please enter a valid supplier ID.")
            new_supplier_id=input('Enter Supplier ID:')
        if new_supplier_id=='': 
            cancelled=True
    if cancelled: 
        print('Operation cancelled.')
        
    else:
        f=open('products.txt','a')
        f.write(f'{new_product_id},{new_product_name},{new_price:.2f},{new_stock_quantity},{new_supplier_id}\n')
        f.close()
        print('Product added successfully.') 
        
def record_sale(): 
    print('--- Record a Sale ---')
    cancelled= False

    #product id
    product_id= input('Enter Product ID: ')
    found =False
    while found==False and product_id!= '':
        f=open('products.txt','r')
        line = f.readline()
        while line !='':
            parts = line.strip().split(',')
            if parts[0]==product_id:
                found = True
                price= float(parts[2])
                stock = int(parts[3])
            line = f.readline()
        f.close()
        if found == False:
            print(f'Error Product ID "{product_id}" not found. Please enter a valid product ID')
            product_id = input('Enter Product ID:')
    if product_id=='':
        cancelled=True
#date
    if cancelled==False:
         sale_date = input('Enter date(e.g., 2026-03-15):')
         if sale_date =='':
              cancelled = True

    #the quantity
    if cancelled==False:
        quantity = input('Enter quantity sold:')
        valid=False
        while valid ==False and quantity!='':
            if quantity.isdigit()==False or int(quantity)<=0:
                print('Error, Quantity must be greater than 0')
                quantity = input('Enter quantity sold:')
            elif int(quantity)>stock: 
                print(f'Error. Insufficient stock. Only {stock} units avalable')
                quantity=input('Enter quantity sold:')
            else:
                valid=True
        if quantity=='':
            cancelled=True

        else:
            quantity =int(quantity)
#save
    if cancelled: 
        print('Opperation cancelled')
    else:
        max_num=0
        f=open('sales.txt','r')
        line= f.readline()
        while line!='':
            parts=line.strip().split(',')
            num= int(parts[0][1:])
            if num>max_num:
                max_num=num
            line=f.readline()
        f.close()
        new_num = max_num+1
        new_sale_id=f'S{new_num:03d}'

        total_price=quantity*price 
        remaining=stock- quantity 
        #add sale
        f=open('sales.txt','a')
        f.write(f'{new_sale_id},{product_id},{sale_date},{quantity},{total_price:.2f}\n')
        f.close()
        #update stock
        new_content=''
        f=open('products.txt','r')
        line =f.readline()
        while line !='':
            parts=line.strip().split(',')
            if parts[0] == product_id: 
                parts[3]=str(remaining)
            new_content= new_content + ','.join(parts)+'\n'
            line=f.readline()
        f.close()
        f=open('products.txt','w') 
        f.write(new_content)
        f.close()
        print(f'Sales recorded successfully. Sale ID:{new_sale_id}, Total Price:${total_price:.2f}')
        print(f'Stock updated:{remaining}unit (s) remaining')

def restock_product():
    print('--- Restock Product---')
    product_id = input('Enter product ID to Restock:')
    cancelled=False
    found=False
    stock=0  
    while found ==False and product_id!='':
        f=open('products.txt','r')
        line=f.readline()
        while line !='':
            parts=line.strip().split(',')
            if parts[0]== product_id:
                found =True
                stock= int( parts[3])
            line=f.readline()
        f.close()
        #when. its not found
        if found ==False:
            print(f'Error: Product ID: "{product_id}" is Not found')
            product_id=input('Enter product Id to restock:')
    if product_id=='':
        cancelled=True

    quantity=''
    if cancelled==False:
        quantity=input('Enter quantity to add:')
        valid =False
        while (valid ==False) and (quantity!=''):
            if quantity.isdigit()==False:
                print('Error, quantity must be greater than 0')
                quantity=input('Enter quantity to add:')
            elif int(quantity)<=0:
                print('Error, quantity must be greater than 0')
                quantity= input('Enter quantity to add:')
            else:
                valid=True 

    if cancelled ==True: 
        print('Opperation cancelled')
    else:
        quantity= int(quantity)
        new_stock = stock+quantity

        new_content=''
        f= open('products.txt','r')
        line=f.readline()
        while line!='':
            parts=line.strip().split(',')
            if parts[0]==product_id:
                parts[3]= str(new_stock)
            new_content= new_content+','.join(parts)+'\n'
            line=f.readline()
        f.close()
        f=open('products.txt','w')
        f.write(new_content)
        f.close()
        print(f'Stock updated {product_id} now has {new_stock} units in stock')

def delete_discontinued_product():
    print("--- Delete Discontinued Product ---")
    product_id=input("Enter Product ID to delete: ").strip()
    for index in range(len(products)):
        product = products[index]
        if product[0]== product_id:
            print(
                f"Product found: {product[1]} (${product[2]:.2f})"
                f" - {product[3]} unit(s) in stock"
            )
            confirmation =input(
                "Are you sure you want to delete this product "
                "and all its sales records? (yes/no): "
            ).strip().lower()

            if confirmation!= "yes":
                print("Deletion cancelled.")
                return

            del products[index]

            for sale_index in range(len(sales) - 1, -1, -1):
                if sales[sale_index][1] == product_id:
                    del sales[sale_index]

            print(
                f"Product {product_id} and all associated sales "
                "records have been deleted."
            )
            return

    print(f"Error: Product ID '{product_id}' not found.")


def search_products_by_supplier():
    print("--- Search Products by Supplier ---")
    supplier_id = input("Enter Supplier ID: ").strip()
    matching_products = []
    for product in products:
        if product[4] == supplier_id:
            matching_products.append(product)
    if len(matching_products) == 0:
        print("No products found for this supplier.")
        return
    supplier_name="" 
    for supplier in suppliers:
        if supplier[0] == supplier_id:
            supplier_name = supplier[1]
            break

    print(f"--- Products Supplied by {supplier_id}: {supplier_name} ---")
    print(f"{'Product ID':<12}{'Product Name':<26}{'Price':>7}{'Stock':>8}")
    print("-" * 53)
    for product in matching_products:
        print(
            f"{product[0]:<12}{product[1]:<26}"
            f"{product[2]:>7.2f}{product[3]:>8}"
        )
    print("-" * 53)


def search_low_stock():
    print("--- Search Products Below Stock Threshold ---")
    try:
        threshold = int(input("Enter the stock threshold: "))
    except ValueError:
        print("Error: Stock threshold must be a whole number.")
        return
        
    matching_products= [] 
    for product in products:
        if product[3]< threshold:
            matching_products.append(product)
    if len(matching_products)== 0:
        print("No products found below that stock threshold.")
        return
    print(f"--- Products Below {threshold} Unit(s) in Stock ---")
    print(f"{'Product ID':<12}{'Product Name':<26}{'Stock':>7}")
    print("-" * 45)
    for product in matching_products: 
        print(f"{product[0]:<12}{product[1]:<26}{product[3]:>7}")

    print("-" * 45)


def display_sales_report_by_date():
    print("--- Display Sales Report by Date ---")
    report_date=input("Enter the date to search for (e.g., 2026-03-15): ").strip()

    matching_sales = [] 
    for sale in sales:
        if sale[2] ==report_date:
            matching_sales.append(sale)

    if len(matching_sales) == 0:
        print("No sales found for that date.")
        return
    print(f"--- Sales Report for {report_date} ---")
    print(
        f"{'Sale ID':<10}{'Product ID':<12}{'Product Name':<26}"
        f"{'Qty Sold':>9}{'Total Price':>14}"
    )
    print("-" * 71)
    total_revenue=0
    for sale in matching_sales:
        product_name= ""
        for product in products:
            if product[0]==sale[1]: 
                product_name = product[1]
                break
        print(
            f"{sale[0]:<10}{sale[1]:<12}{product_name:<26}"
            f"{sale[3]:>9}{sale[4]:>14.2f}" 
        )
        total_revenue+=sale[4]

    print("-" * 71) 
    print(f"Total Revenue for this date: ${total_revenue:,.2f}")

def calculate_total_revenue_per_product():
    print("--- Calculate Total Revenue per Product ---")
    product_id = input("Enter Product ID: ").strip() 

    product_name =""
    for product in products:
        if product[0]==product_id:
            product_name=product[1]
            break

    if product_name== "": 
        print(f"Error: Product ID '{product_id}' not found.")
        return

    total_units=0
    total_revenue  = 0

    for sale in sales:
        if sale[1] == product_id:
            total_units += sale[3]
            total_revenue += sale[4]

    if total_units== 0:
        print("No sales found for this product. Total Revenue: $0.00")
        return

    print("-" * 39)
    print("Revenue Report")
    print(f"Product: {product_name}")
    print(f"Total Units Sold: {total_units}")
    print(f"Total Revenue: ${total_revenue:.2f}")
    print("-" * 39)

def display_top_selling_product():
    print("--- Display Top-Selling Products ---")
    if len(sales) ==0:
        print("No sales data available.")
        return

    top_products= []
    for product in products:
        total_units = 0
        total_revenue = 0

        for sale in sales:
            if sale[1] ==product[0]:
                total_units+= sale[3]
                total_revenue+= sale[4]
        if total_units >0:
            top_products.append([product[0], product[1],
                                 total_units, total_revenue])

    for i in range(len(top_products)): 
        for j in range(i + 1, len(top_products)):
            
            if top_products[j][2] >top_products[i][2]:
                top_products[i], top_products[j] = top_products[j], top_products[i]

            elif top_products[j][2]== top_products[i][2]:
                if top_products[j][0]< top_products[i][0]:
                    top_products[i], top_products[j] = top_products[j], top_products[i]

    for i in range(min(3, len(top_products))):
        product = top_products[i]
        print(f"{i+1}. {product[1]} - {product[2]} unit(s) sold - ${product[3]:.2f} revenue")

products=[]
sales =[]
suppliers= [] 

def read_data():
    """Load data from text files into the global 2D lists."""
    global products, sales, suppliers
    try:
        f = open('products.txt', 'r')
        line = f.readline()
        while line!= '':
            text =line.strip()
            if text != '':
                parts = text.split(',')
                products.append([parts[0], parts[1], float(parts[2]), int(parts[3]), parts[4]])
            line = f.readline()
        f.close()

        f = open('sales.txt', 'r')
        line = f.readline()
        while line!= '':
            text = line.strip()
            if text != '': 
                parts = text.split(',')
                sales.append([parts[0], parts[1], parts[2], int(parts[3]), float(parts[4])])
            line = f.readline()
        f.close()

        f = open('suppliers.txt', 'r')
        line=f.readline()
        while line != '':
            text =line.strip()
            if text != '':
                parts = text.split(',')
                suppliers.append([parts[0], parts[1], parts[2]])
            line =f.readline()
        f.close()
    except FileNotFoundError:
        products =[]
        sales = [] 
        suppliers = []
        print('Some files are missing. Starting with empty data.')


def save_and_exit():
    print("Saving all data to files...")

    try:
        with open("products.txt", "w") as file:
            for product in products:
                file.write(f"{product[0]},{product[1]},{product[2]:.2f},{product[3]},{product[4]}\n")
        with open("sales.txt", "w") as file:
            for sale in sales:
                file.write(f"{sale[0]},{sale[1]},{sale[2]},{sale[3]},{sale[4]:.2f}\n")
        with open("suppliers.txt", "w") as file: 
            for supplier in suppliers:
                file.write(f"{supplier[0]},{supplier[1]},{supplier[2]}\n")
        print("Data saved successfully. Exiting program.")

    except IOError:
        print("Error: Unable to save data.")

menu()
