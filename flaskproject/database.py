from flask_sqlalchemy import SQLAlchemy
db=SQLAlchemy()

class Pythonflask(db.Model):
    Id=db.Column(db.Integer,primary_key=True)
    Name=db.Column(db.String(100))
    Age=db.Column(db.Integer)
    Rollno=db.Column(db.Integer)
    Coursesjoin=db.Column(db.String(100))


def __repr__(self):
    return self.name