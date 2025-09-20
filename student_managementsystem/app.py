from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError

app = Flask(__name__)
app.secret_key = "supersecretkey"  # needed for flash messages

# Configure database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
db = SQLAlchemy(app)

# Database Model
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    course = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)

# Home route
@app.route('/')
def index():
    students = Student.query.all()
    return render_template('index.html', students=students)

# Add Student
@app.route('/add', methods=['POST'])
def add_student():
    name = request.form['student_name']
    course = request.form['course']
    email = request.form['email']
    new_student = Student(name=name, course=course, email=email)
    db.session.add(new_student)

    try:
        db.session.commit()
        flash("✅ Student added successfully!", "success")
    except IntegrityError:
        db.session.rollback()
        flash("⚠ Email already exists! Please use a different one.", "danger")

    return redirect(url_for('index'))

# Delete Student
@app.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    flash("🗑 Student deleted successfully!", "success")
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)