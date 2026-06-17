from flask import Flask,render_template,request,redirect,url_for,flash
from database import get_products,create_user,get_sales,get_stock,insert_products,check_user_exists,insert_sales,insert_stock,check_available_stock
from flask_bcrypt import Bcrypt


app=Flask(__name__)

#bcrypt instance with flask app
bcrypt = Bcrypt(app)

app.secret_key="3422wafuladavid1987@gmail"

#index route
@app.route('/')
def home():
    number=100

    return render_template("index.html",value=number)

#products
@app.route('/products')
def products():
    products_data=get_products()
    return render_template("products.html",products_data=products_data)
@app.route('/add_products',methods=['GET','POST'])
def add_products():
    if request.method=='POST':
        product_name= request.form['p_name']
        buying_price=request.form['b_price']
        selling_price=request.form['s_price']

        new_product=(product_name,buying_price,selling_price)
        insert_products(new_product)
        flash("product added successfuly",'success')

    return redirect(url_for('products'))

    
        


#sales route
@app.route('/sales')
def sales():
    sales_data=get_sales()
    products=get_products()
    return render_template("sales.html",sales_data=sales_data,products=products)
#add sales
@app.route('/make_sales',methods=['GET','POST'])
def make_sales():
    if request.method=='POST':
        product_id= request.form['pid']
        quantity=request.form['qty']
       

        new_sales=(product_id,quantity)
        insert_sales(new_sales)
        available_stock=check_available_stock(product_id)
        if available_stock < float(quantity):
         flash("insufficient stock,add more",'danger')
         return redirect(url_for('sales'))
        
    insert_sales(new_sales)
    flash("sales added successfuly","success")
    return redirect(url_for('sales'))





#Stock route
@app.route('/stock')
def stock():
    stock_data=get_stock()
    products=get_products()
    return render_template("stock.html",stock_data=stock_data,products=products)
#adding_stock
@app.route('/add_stock',methods=['GET','POST'])
def add_stock():
    if request.method=='POST':
        product_id=request.form['pid']
        stock_quantity=request.form['s_qty']

        new_stock=(product_id,stock_quantity)
        insert_stock(new_stock)
        flash("stock added successfuly","success")

    return redirect(url_for("stock"))


#dashboard route
@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")

#register route
@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        full_name=request.form['full_name']
        email=request.form['email']
        phone_number=request.form['phone_number']
        password=request.form['password']
    existing_user=check_user_exists(email)
    if not existing_user:
        hashed_password=bcrypt.generate_password_hash(password).decode('utf-8')
        new_user=(full_name,email,phone_number,hashed_password)
        create_user(new_user)
        flash("user registered successfully","success")
        return redirect(url_for('login'))
    else:
        flash("user already exists,please login","danger")

    return render_template("register.html")

#login route
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        email=request.form['email']
        password=request.form['password']
        user=check_user_exists(email)
        if user:
            if bcrypt.check_password_hash(user[4],password):
                flash("login successful","success")
                return redirect(url_for('dashboard'))
            else:
                flash("invalid email or password",'danger')
        else:
            flash("invalid email or password","danger")
    return redirect(url_for("login"))
        
    
    return render_template("login.html")

#run your application

app.run(debug = True)




