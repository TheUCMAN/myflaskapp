from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configure SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)

# Define a simple model (table)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)

@app.route('/')
def index():
    return render_template('index.html')

# Extra route to test database
@app.route('/add/<username>')
def add_user(username):
    user = User(name=username)
    db.session.add(user)
    db.session.commit()
    return f"User {username} added!"

@app.route('/list')
def list_users():
    users = User.query.all()
    return '<br>'.join([u.name for u in users])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
