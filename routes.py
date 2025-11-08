from flask import render_template, url_for, request, redirect, url_for
from flask_login import login_user, logout_user, current_user, login_required
from models import Person, User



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
            
    
    
def user_auth(app, db, bcrypt):
    # simple login
 
    @app.route('/dashboard')
    @login_required
    def dashboard():
        return render_template('dashboard.html')
    
    @app.route('/signup', methods=['GET','POST'])
    def signup():
        if request.method == 'GET':
            return render_template('signup.html')
        elif request.method == 'POST':
            username = request.form.get('username')
            password = request.form.get('password')
            role = request.form.get('role')
            bio = request.form.get('bio')
            
            # hash password
            
            hashed_password = bcrypt.generate_password_hash(password)
            
            user = User(username = username, password = hashed_password, role=role, bio=bio)
            
            db.session.add(user)
            db.session.commit()
            
            return redirect(url_for('login'))
        
    
    
    @app.route('/login', methods=['GET','POST'])
    def login():
      if request.method == 'GET':
            return render_template('login.html')
      elif request.method == 'POST':
            username = request.form.get('username')
            password = request.form.get('password')
            
            
            # get user 
            
            user = User.query.filter(User.username == username).first()
            
            if user:
                if bcrypt.check_password_hash(user.password, password):
                   login_user(user)
                   return redirect(url_for('dashboard'))
                else:
                   return redirect(url_for('login'))
            else:
                return redirect(url_for('login'))
            
    
    
    @app.route('/logout')
    def logout():
        logout_user()
        
        return redirect(url_for('login'))