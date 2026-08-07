from flask import Flask, render_template, redirect,request
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
import logging



app = Flask(__name__)
Scss(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
# Optional but recommended to suppress a common warning:
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False 
db = SQLAlchemy(app)

# Create the database Model
class MyTask(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String, nullable=False)
    complete = db.Column(db.Integer, default=0)
    # Passed function reference (no parenthesis) so it executes dynamically on creation
    created = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f"Task :  {self.id}" # Fixed the typo 'Tasl'

# Automatically create the database file and tables if they don't exist
with app.app_context():
    db.create_all()

@app.route("/",methods=["GET","POST"]) # on my first page what can i do send and recieve data
def index():
    # ADDING A TASK 
    if request.method=='POST':
        current_task=request.form.get('content')
        if current_task=='':
            return render_template("Missing_input_handler.html" , missing_task="current_task")
        new_task=MyTask(content=current_task)
        try:
            db.session.add(new_task)
            db.session.commit()
            return redirect('/')
        except Exception as e:
            print("\n")
            print("%%%"*20)
            print("Catched Excception\n")
            print(f"Error : {e}")
            print("\n")
            print("%%%"*20)
            return e
        print("%%%"*20)
      # AND SEEING MY TASKS 
    else:
        tasks=MyTask.query.order_by(MyTask.created).all()
        return render_template('index.html',tasks=tasks)
        

  
@app.route("/delete/<int:id>")
def delete(id):
    delete_task=MyTask.query.get_or_404(id)
    try:
        db.session.delete(delete_task)
        db.session.commit()
        return redirect("/")
        
    except Exception as e:
        print(e)
        return e

@app.route("/update/<int:id>",methods=['GET','POST'])
def update(id):
    task=MyTask.query.get_or_404(id) 
    if request.method=='GET':
      return render_template("edit.html",id=id) 
    if request.method=='POST':
        new_content=request.form.get("updated_content")
        try:
            task.content=new_content
            db.session.commit()
            return redirect("/")
        except Exception as e:
            print("%%%"*20)
            print(e,"HELoo")
            print("%%%"*20)
            
    




    
if __name__ == "__main__":
    app.run(debug=True)
