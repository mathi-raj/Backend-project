from flask import Flask,render_template,request,redirect,url_for
from database import db,Pythonflask
from flask_migrate import Migrate


app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='mysql+pymysql://root:@localhost/Flaskproject'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db.init_app(app)
Migrate=Migrate(app,db)


@app.route('/')
def homepage():
    all_details=Pythonflask.query.all()
    return render_template('Home.html',details=all_details)

@app.route('/add',methods=['GET','POST'])
def Add_Details():
    if request.method=="POST":
        name=request.form['name']
        age=request.form['age']
        rollno=request.form['rollno']
        course=request.form['course']
        new_details=Pythonflask(Name=name,Age=age,Rollno=rollno,Coursesjoin=course)
        db.session.add(new_details)
        db.session.commit()
    return render_template('AddDetails.html')

@app.route('/edit/<int:id>',methods=['GET','POST'])
def Edit_Details(id):
    datas=Pythonflask.query.get(id)
    if request.method=="POST":
        datas.Name=request.form['name']
        datas.Age=request.form['age']
        datas.Rollno=request.form['rollno']
        datas.Coursesjoin=request.form['course']
        db.session.commit()
    return render_template('EditDetails.html',details=datas)

@app.route('/delete/<int:id>')
def Delete_Details(id):
    datas=Pythonflask.query.get(id)
    db.session.delete(datas)
    db.session.commit()

    return redirect(url_for('homepage'))





if __name__ == '__main__':
    app.run( debug=True)