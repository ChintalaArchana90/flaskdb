from app import db
class CustomerModel(db.Model):
    __tablename__='customers'
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(30))
    email=db.Column(db.String(50))
    address=db.Column(db.String(200))
    
    def __init__(self,name,email,address):  
        self.name=name
        self.email=email
        self.address=address
        

