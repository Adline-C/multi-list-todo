from flask import Flask, jsonify
app = Flask(__name__)

sample=[{"name": "Learn Flask", "done": False}, {"name": "Learn Python", "done": True}, {"name": "Learn SQLite", "done": False}]
@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/about')
def about():
    return "This is a multi-to-do list."

@app.route('/items')
def items():
    return jsonify(sample)

@app.route('/items/<int:id>')
def get_item(id):
    if id < 0 or id > len(sample)-1:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(sample[id])

if __name__ == '__main__':
    app.run(debug=True)