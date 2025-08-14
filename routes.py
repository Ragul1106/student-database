from flask import render_template, request, redirect, url_for, flash
from models import db, Student

def init_routes(app):
    @app.route('/')
    def index():
        students = Student.query.all()
        return render_template('index.html', students=students)

    @app.route('/add', methods=['GET', 'POST'])
    def add_student():
        if request.method == 'POST':
            name = request.form['name']
            roll_no = request.form['roll_no']
            email = request.form['email']
            age = request.form['age']

            try:
                new_student = Student(name=name, roll_no=roll_no, email=email, age=age)
                db.session.add(new_student)
                db.session.commit()
                flash('Student added successfully!', 'success')
                return redirect(url_for('index'))
            except Exception as e:
                flash(str(e), 'danger')
        return render_template('add_student.html')

    @app.route('/edit/<int:id>', methods=['GET', 'POST'])
    def edit_student(id):
        student = Student.query.get_or_404(id)
        if request.method == 'POST':
            student.name = request.form['name']
            student.roll_no = request.form['roll_no']
            student.email = request.form['email']
            student.age = request.form['age']
            try:
                db.session.commit()
                flash('Student updated successfully!', 'success')
                return redirect(url_for('index'))
            except Exception as e:
                flash(str(e), 'danger')
        return render_template('edit_student.html', student=student)

    @app.route('/delete/<int:id>')
    def delete_student(id):
        student = Student.query.get_or_404(id)
        db.session.delete(student)
        db.session.commit()
        flash('Student deleted successfully!', 'success')
        return redirect(url_for('index'))
