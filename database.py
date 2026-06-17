import psycopg2
conn=psycopg2.connect(user='postgres',password='3422',host='localhost',port='5432',database='my_duka')
#open cursor to perform db operation
cur=conn.cursor()
cur.execute('select * from products')
products_data=cur.fetchall()
print(products_data)

cur.execute("select* from sales")
sales_data=cur.fetchall()
print(sales_data)


cur.execute("select* from stock")
stock_data=cur.fetchall()
print(stock_data)


cur.execute("insert into products(name,buying_price,selling_price) values('fridge',45000,5500)")
conn.commit()
print(products_data)

def insert_products(values):
    cur.execute(f"insert into products(name,buying_price,selling_price)values{values}")
    conn.commit()

product1=('Samsung phone',30000,40000)
product2=('LG Tv',50000,60000)

insert_products(product1)
insert_products(product2)



def insert_products4(values):
    cur.execute(f"insert into products(name,buying_price,selling_price)values{values}")
    conn.commit()
    products5=('sofaset',25000,30000)
    products6=('table',6000,7000)
    products7=('Bed',40000,56000)

    insert_products(products5)
    insert_products(products6)
    insert_products(products7)


def insert_products2(values):
    cur.execute("insert into products(name,buying_price,selling_price)values(%s,%s,%s)",values)
    conn.commit()

products3=('Book',1200,1800)
insert_products2(products3)

def insert_products8(values):
    cur.execute("insert into products(name,buying_price,selling_price)values(%s,%s,%s)" ,values)
    conn.commit()
    
    products9=('Hen',900,1500)
    insert_products8(products9)




def get_products():
    cur.execute("select * from products")
    products_data=cur.fetchall()
    return products_data
products=get_products()
print(products)


def get_sales():
    cur.execute("select * from sales")
    sales_data=cur.fetchall()
    return sales_data

sales=get_sales()
print(sales)


def get_stock():
    cur.execute('select * from stock')
    stock_data=cur.fetchall()
    return stock_data
stock=get_stock()
print(stock)


def insert_sales(values):
    cur.execute(f"insert into sales(pid,quantity)values{values}")
    conn.commit()

    sales1=(1,5)
    insert_sales(sales1)



def insert_sales2(values):
    cur.execute('insert into sales(pid,quantity)values(%s,%s)',values)
    conn.commit()

    sales3=(3,10)
    insert_sales2(sales3)


def insert_stock(values):
    cur.execute(f"insert into stock(pid,stock_quantity)values{values}")
    conn.commit()

    stock1=(1,4)
    stock2=(3,5)
    insert_stock(stock1)
    insert_stock(stock2)

    

cur.execute ("select date (sales.created_at) as date,sum(sales.quantity * products.selling_price) as total_sales from sales  join  products on products.id=sales.pid group by date");
sales_data=cur.fetchall()
print(sales_data)

def sales_per_day():
    cur.execute(''' select date(sales.created _at) as date,sum(sales.quantity * products.selling_price) as total_sales from sales join products on product.id=sales.pid group by date;
                
''')
    daily_sales=cur.fetchall()
    return daily_sales


cur.execute("select date(sales.created_at) as date, sum(sales. quantity * products.selling_price-buying_price) as total_sales  from sales join products on products.id=sales.pid group by date;")
conn.commit()
def  profit_per_day():
    cur.execute('''select date(sales.created_at) as date,sum(sales.quantity * products.selling_price-buying_price) as total_sales from sales join products on products.id=sales.pid group by date;
                
''') 
    daily_profit=cur.fetchall()
    return daily_profit

profit=profit_per_day()
print(profit)

cur.execute(''' select products.name as p_name,sum(sales.quantity * products.selling_price) as total_sales from products join sales on sales.pid =products.id group by p_name;
            
''')

def sales_per_product():
    cur.execute(""" Select products.name as p_name, sum(sales.quantitity * products.selling_price) as total_sales from products join sales on sales.pid=products.id group by p_name;
                
                
""" )
    products_sales=cur.fetchall()
    return products_sales


def check_available_stock(pid):
    cur.execute("select sum(stock_quantity)from stock where pid=%s" (pid,))
    total_stock=cur.fetchone()[0] or 0
    
    cur.execute("select sum(sales.quantity)from sales where pid=%s,(pid,)")
    total_sold=cur.fetchone()[0] or 0

    return total_stock-total_sold



def check_user_exists(email):
    cur.execute("select *from user where email=%s",(email,))
    user=cur.fetchone()
    return user

def create_user(user_details):
    cur.execute("insert into users(full_name,email,phone_number,password)values(%s,%s,%s,%s)",user_details)
    conn.commit()