from flask import Flask, render_template, redirect
import os

app = Flask(__name__)
db_file = 'count.txt'

# Ensure the file exists
if not os.path.exists(db_file):
    with open(db_file, 'w') as f:
        f.write('0')

def read_count():
    with open(db_file, 'r') as f:
        return int(f.read())

def write_count(count):
    with open(db_file, 'w') as f:
        f.write(str(count))

@app.route('/')
def index():
    count = read_count()
    return render_template('index.html', count=count)

@app.route('/add')
def add():
    count = read_count() + 1
    write_count(count)
    return redirect('/')
    
if __name__ == '__main__':
    app.run(debug=True)
