from flask import Flask, render_template, request, redirect, url_for
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
Scss(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)

class patients(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient = db.Column(db.String(200), nullable=False)
    disorder = db.Column(db.String(200), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    address = db.Column(db.String(200), nullable=False)
    diagnosis = db.Column(db.DateTime, nullable=False, default=db.func.current_timestamp())

    def __repr__(self):
        return f"Patient {self.id}"
with app.app_context():
    db.create_all()
@app.route('/', methods=['GET', 'POST'])
def raelhomepage():
    if request.method == 'POST':
        patient = request.form['patient']
        disorder = request.form['disorder']
        age = request.form['age']
        address = request.form['address']
        new_patient = patients(patient=patient, disorder=disorder, age=age, address=address)
        try:
            db.session.add(new_patient)
            db.session.commit()
            return redirect('/')
        except Exception as e:
            print(f"Error: {e}")
            return f"Error: {e}"
    else:
        mypatients = patients.query.order_by(patients.id).all()
        return render_template("raelhomepage.html", mypatients=mypatients)

@app.route('/delete/<int:id>')
def delete(id):
    patients_to_delete = patients.query.get_or_404(id)
    try:
        db.session.delete(patients_to_delete)
        db.session.commit()
        return redirect('/')
    except Exception as e:
        print(f"Error: {e}")
        return f"Error: {e}"

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    patient = patients.query.get_or_404(id)
    if request.method == 'POST':
        patient.patient = request.form['patient']
        patient.disorder = request.form['disorder']
        patient.age = request.form['age']
        patient.address = request.form['address']
        try:
            db.session.commit()
            return redirect('/')
        except Exception as e:
            print(f"Error: {e}")
            return f"Error: {e}"
    else:
        return  render_template('raelupdate.html', patient=patient)
@app.route('/content')
def content():
    return render_template('raelcontent.html')
@app.route('/contactus')
def contactus():
    return render_template('contactus.html')
@app.route('/aboutus')
def aboutus():
    return render_template('aboutus.html')
if __name__ == "__main__":
    app.run(debug=True)