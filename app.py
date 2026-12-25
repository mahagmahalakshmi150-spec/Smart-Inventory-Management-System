from decimal import Decimal
from flask import Flask, render_template, request, redirect, url_for, flash
import os
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": os.environ.get("MYSQL_PASSWORD"),
    "database": "smart_inventory"
}

def db():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def dashboard():
    con=db(); cur=con.cursor(dictionary=True)
    cur.execute("SELECT COUNT(*) n FROM products"); products=cur.fetchone()['n']
    cur.execute("SELECT COALESCE(SUM(quantity),0) n FROM products"); stock=cur.fetchone()['n']
    cur.execute("SELECT COUNT(*) n FROM suppliers"); suppliers=cur.fetchone()['n']
    cur.execute("SELECT COALESCE(SUM(total_amount),0) n FROM sales WHERE DATE(sale_date)=CURDATE()"); today=cur.fetchone()['n']
    cur.execute("SELECT product_name,quantity,reorder_level FROM products WHERE quantity<=reorder_level ORDER BY quantity")
    low=cur.fetchall(); cur.close(); con.close()
    return render_template('dashboard.html', products=products, stock=stock, suppliers=suppliers, today=today, low=low)

@app.route('/products', methods=['GET','POST'])
def products_page():
    con=db(); cur=con.cursor(dictionary=True)
    if request.method=='POST':
        try:
            name=request.form['product_name'].strip(); cat=request.form.get('category_id') or None
            price=Decimal(request.form['price']); qty=int(request.form['quantity']); reorder=int(request.form.get('reorder_level',5))
            if not name or price<0 or qty<0 or reorder<0: raise ValueError('Enter valid non-negative values.')
            cur.execute('INSERT INTO products(product_name,category_id,price,quantity,reorder_level) VALUES(%s,%s,%s,%s,%s)',(name,cat,price,qty,reorder)); con.commit(); flash('Product added.')
        except (ValueError,Error) as e: con.rollback(); flash(str(e))
        cur.close(); con.close(); return redirect(url_for('products_page'))
    cur.execute('SELECT p.*,c.category_name FROM products p LEFT JOIN categories c ON p.category_id=c.category_id ORDER BY p.product_id DESC'); rows=cur.fetchall()
    cur.execute('SELECT * FROM categories ORDER BY category_name'); cats=cur.fetchall(); cur.close(); con.close()
    return render_template('products.html', rows=rows, cats=cats)

@app.route('/categories', methods=['GET','POST'])
def categories_page():
    con=db(); cur=con.cursor(dictionary=True)
    if request.method=='POST':
        try: cur.execute('INSERT INTO categories(category_name) VALUES(%s)',(request.form['category_name'].strip(),)); con.commit(); flash('Category added.')
        except Error as e: con.rollback(); flash(str(e))
        cur.close(); con.close(); return redirect(url_for('categories_page'))
    cur.execute('SELECT * FROM categories ORDER BY category_name'); rows=cur.fetchall(); cur.close(); con.close()
    return render_template('categories.html', rows=rows)

@app.route('/suppliers', methods=['GET','POST'])
def suppliers_page():
    con=db(); cur=con.cursor(dictionary=True)
    if request.method=='POST':
        name=request.form['supplier_name'].strip()
        if name: cur.execute('INSERT INTO suppliers(supplier_name,phone,email) VALUES(%s,%s,%s)',(name,request.form.get('phone'),request.form.get('email'))); con.commit(); flash('Supplier added.')
        cur.close(); con.close(); return redirect(url_for('suppliers_page'))
    cur.execute('SELECT * FROM suppliers ORDER BY supplier_id DESC'); rows=cur.fetchall(); cur.close(); con.close()
    return render_template('suppliers.html', rows=rows)

@app.route('/purchases', methods=['GET','POST'])
def purchases_page():
    con=db(); cur=con.cursor(dictionary=True)
    if request.method=='POST':
        try:
            sid=request.form.get('supplier_id') or None; pid=int(request.form['product_id']); qty=int(request.form['quantity']); cost=Decimal(request.form['unit_cost'])
            if qty<=0 or cost<0: raise ValueError('Quantity must be positive and cost cannot be negative.')
            cur.execute('SELECT product_id FROM products WHERE product_id=%s',(pid,))
            if not cur.fetchone(): raise ValueError('Choose a valid product.')
            total=cost*qty; cur.execute('INSERT INTO purchases(supplier_id,total_amount) VALUES(%s,%s)',(sid,total)); purchase_id=cur.lastrowid
            cur.execute('INSERT INTO purchase_items(purchase_id,product_id,quantity,unit_cost) VALUES(%s,%s,%s,%s)',(purchase_id,pid,qty,cost))
            cur.execute('UPDATE products SET quantity=quantity+%s WHERE product_id=%s',(qty,pid)); con.commit(); flash('Purchase saved; stock increased.')
        except (ValueError,Error) as e: con.rollback(); flash(str(e))
        cur.close(); con.close(); return redirect(url_for('purchases_page'))
    cur.execute('SELECT * FROM suppliers ORDER BY supplier_name'); suppliers=cur.fetchall()
    cur.execute('SELECT * FROM products ORDER BY product_name'); products=cur.fetchall()
    cur.execute('SELECT pu.*,s.supplier_name FROM purchases pu LEFT JOIN suppliers s ON pu.supplier_id=s.supplier_id ORDER BY purchase_id DESC LIMIT 20'); history=cur.fetchall()
    cur.close(); con.close(); return render_template('purchases.html', suppliers=suppliers, products=products, history=history)

@app.route('/sales', methods=['GET','POST'])
def sales_page():
    con=db(); cur=con.cursor(dictionary=True)
    if request.method=='POST':
        try:
            pid=int(request.form['product_id']); qty=int(request.form['quantity'])
            if qty<=0: raise ValueError('Quantity must be positive.')
            cur.execute('SELECT price,quantity FROM products WHERE product_id=%s FOR UPDATE',(pid,)); p=cur.fetchone()
            if not p: raise ValueError('Choose a valid product.')
            if p['quantity']<qty: raise ValueError('Insufficient stock.')
            total=p['price']*qty; cur.execute('INSERT INTO sales(total_amount) VALUES(%s)',(total,)); sale_id=cur.lastrowid
            cur.execute('INSERT INTO sale_items(sale_id,product_id,quantity,unit_price) VALUES(%s,%s,%s,%s)',(sale_id,pid,qty,p['price']))
            cur.execute('UPDATE products SET quantity=quantity-%s WHERE product_id=%s',(qty,pid)); con.commit(); flash('Sale saved; stock reduced.')
        except (ValueError,Error) as e: con.rollback(); flash(str(e))
        cur.close(); con.close(); return redirect(url_for('sales_page'))
    cur.execute('SELECT * FROM products WHERE quantity>0 ORDER BY product_name'); products=cur.fetchall()
    cur.execute('SELECT s.*,GROUP_CONCAT(CONCAT(p.product_name," x ",si.quantity) SEPARATOR ", ") items FROM sales s JOIN sale_items si ON s.sale_id=si.sale_id JOIN products p ON p.product_id=si.product_id GROUP BY s.sale_id ORDER BY s.sale_id DESC LIMIT 20'); history=cur.fetchall()
    cur.close(); con.close(); return render_template('sales.html', products=products, history=history)

@app.route('/reports')
def reports_page():
    con=db(); cur=con.cursor(dictionary=True)
    cur.execute('SELECT product_name,quantity,price,(quantity*price) stock_value FROM products ORDER BY stock_value DESC'); stock=cur.fetchall()
    cur.execute('SELECT COALESCE(SUM(total_amount),0) total FROM sales'); sales=cur.fetchone()['total']
    cur.execute('SELECT COALESCE(SUM(total_amount),0) total FROM purchases'); purchases=cur.fetchone()['total']
    cur.close(); con.close(); return render_template('reports.html', stock=stock, sales=sales, purchases=purchases)

if __name__=='__main__':
    app.run(debug=True) 

