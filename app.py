import os
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model
class MandiRate(db.Model):
    __tablename__ = 'mandi_rates'
    id = db.Column(db.Integer, primary_key=True)
    crop_name = db.Column(db.String(100))
    price = db.Column(db.String(50))
    mandi_name = db.Column(db.String(100))

@app.route('/')
def home():
    rates = MandiRate.query.all()
    return render_template('index.html', rates=rates)

if __name__ == '__main__':
    app.run()
    
