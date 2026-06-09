from flask import Flask
app=Flask(__name__)


@app.route('/')#-->decorator function
def home():#--> view function
    return "Hello world,this is home" # data to be returned

# product route
@app.route("/products")
def products():
    return "products section"

#sales route
@app.route('/sales')
def sales():
    return "sales section"

#stock route
@app.route('/stock')
def stock():
    return[1,2,3,4,5]



#run your application
app.run()