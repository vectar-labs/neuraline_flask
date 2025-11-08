from flask import render_template, url_for, request
from models import Person



def register_routes(app, db):
    @app.route('/', methods=['GET', 'POST'])
    def index():
        
        if request.method == 'POST':
            name = request.form.get('name')
            age = int(request.form.get('age'))
            job = request.form.get('job')
            
            # create new person 
            
            person = Person(name=name, age=age, job=job)
            
            # add to the database
            
            db.session.add(person)
            db.session.commit()
            
            people = Person.query.all()
            return render_template('index.html', people=people)
              
        elif request.method == 'GET':
            people = Person.query.all()
            return render_template('index.html', people=people)
        
    @app.route('/delete/<int:pid>', methods=['DELETE'])
    def delete(pid):
        
        person = Person.query.get(pid)
        if person:
            db.session.delete(person)
            db.session.commit()
        people = Person.query.all()
        return render_template('index.html', people=people)
            
        