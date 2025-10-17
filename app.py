from flask import *
from flask_sqlalchemy import SQLAlchemy
from customer.models import *
app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']='mysql+pymysql://flask_user:flask_123@localhost/my_flask_db'
app.config['SQLALCHEMY_TRACK_MODIFICATION']=False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/sign_up",methods=['GET', 'POST'])
def customer_reg():
    if request.method == "POST":
        # stu_id=request.form.get('stu-id')
        stu_name = request.form.get('full-name')
        email = request.form.get('email')
        password = request.form.get('password')
        phoneno = request.form.get('phone')
        gender=request.form.get('gender')
        print(stu_name,email,password,phoneno,gender)
        new_customer=Customer(name=stu_name,email=email,password=password,phone=phoneno,gender=gender)
        db.session.add(new_customer)
        db.session.commit()
        return redirect(url_for('get_all'))
    else:
        return render_template("signup.html")
        
@app.route("/getall",methods=["GET"])
def get_all():
    customers = Customer.query.all()
    return render_template("getallstudent.html", users=customers)

@app.route("/delete/<int:id>")
def delete_stud(id):
    student=Customer.query.get(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('get_all'))

@app.route("/update/<int:id>",methods=["GET", "POST"])
def update_user(id):
    student=Customer.query.get(id)
    if request.method=='POST':
        student.name = request.form.get('full-name')
        student.email = request.form.get('email')
        student.password = request.form.get('password')
        student.phoneno = request.form.get('phoneno')
        student.gender=request.form.get('gender')
        db.session.commit()
        return redirect(url_for('get_all'))
    else:
        return render_template("signup.html")

@app.route("/search")
def search_user():
    id=request.args.get('query')
    student=Customer.query.get(id)
    if student:
        return render_template("getallstudent.html", users=[student])
    else:
        return render_template("getallstudent.html", users=[])
    
@app.route("/login",methods=['GET', 'POST'])
def cus_login():
    if request.method=="POST":
        email=request.form.get('email')
        password=request.form.get('password')
        custumers=Customer.query.all()
        for i in custumers:
            i.email==email and i.password==password
        return redirect(url_for('get_all'))
    return render_template("login.html")
        
@app.route("/dashboard")
def stu_dashboard():
    male_count=0
    female_count=0
    total_students=0
    custumer=Customer.query.all()
    for i in custumer:
        total_students+=1
        if i.gender=='male':
            male_count+=1
        elif i.gender=='female':
            female_count+=1
    return render_template("dashboard.html",total_students=total_students,male_count=male_count,female_count=female_count)

@app.route("/update-customer/<int:id>",methods=['GET','POST'])
def update_customer(id):
    data=Customer.query.get(id)
    if request.method=="POST":
        data.name = request.form.get('full-name')
        data.email = request.form.get('email')
        data.password = request.form.get('password')
        data.phoneno = request.form.get('phoneno')
        data.gender=request.form.get('gender')
        db.session.commit()
        return redirect(url_for('get_all'))
    else:
        return render_template("update.html",data=data)

if __name__=="__main__":
    app.run(debug=True)     
    