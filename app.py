import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Render mein hum 'DATABASE_URL' naam ka variable banayenge
# Supabase ka link wahan kaam aayega
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

@app.route('/')
def home():
    return "Digital Mandi Portal Live Ho Gaya Hai!"

if __name__ == '__main__':
    app.run()
  
