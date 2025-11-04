from flask import Flask,request,render_template,url_for,redirect,jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:archana@localhost/customers'
db = SQLAlchemy(app)
class CustomerModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    email = db.Column(db.String(50),unique=True)
    address = db.Column(db.String(200))
    def __init__(self,name,email,address):
        self.name = name 
        self.email = email
        self.address = address
with app.app_context():
   
    db.create_all()
   
@app.route('/add',methods=['POST','GET'])
def add_customer():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        address = request.form['address']
        cust = CustomerModel(name,email,address)
        db.session.add(cust)
        db.session.commit()
        return redirect(url_for('getall'))
    return render_template('customer.html')
@app.route('/all')
def getall():
    cust = CustomerModel.query.all()
    # return render_template('customerlist.html',cust=cust)
    return jsonify([{'id':c.id,'name':c.name,'email':c.email,'address':c.address} for c in cust])
@app.route('/delete/<int:id>')
def delete(id):
    cust = CustomerModel.query.get(id)
    db.session.delete(cust)
    db.session.commit()
    return redirect(url_for('getall'))  

@app.route('/update/<int:id>',methods=['POST','GET'])
def update(id): 
    cust = CustomerModel.query.get(id)
    if request.method == 'POST':
        cust.name = request.form['name']
        cust.email = request.form['email']
        cust.address = request.form['address']
        db.session.commit()
        return redirect(url_for('getall'))
    return render_template('update.html',cust=cust)

if __name__ == '__main__':
    app.run(debug=True)