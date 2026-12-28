from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/about')
def about():
    return "This is a multi-to-do list."

@app.route('/items')
def items():
    sample=[{"name": "Learn Flask", "done": False}, {"name": "Learn Python", "done": True}, {"name": "Learn SQLite", "done": False}]
    return jsonify(sample)

if __name__ == '__main__':
    app.run(debug=True)