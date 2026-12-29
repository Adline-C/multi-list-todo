from flask import Flask, request, jsonify, render_template
next_id = 6

lists=[{"id":1,"name":"Alice"},{"id":2,"name":"Bob"},{"id":3,"name":"Charlie"},{"id":4,"name":"Diane"},{"id":5,"name":"Eve"}]
app = Flask(__name__)

@app.route('/')
def greet():
    return render_template('index.html', lists=lists)

@app.route('/lists', methods=['GET'])
def get_lists():
    return jsonify(lists),200

@app.route('/lists',methods=['POST'])
def create_list():
    global next_id
    data=request.get_json(silent=True)
    if not data:
        return jsonify({"error":"Invalid JSON"}),400
    name=data.get("name")
    if not isinstance(name, str):
        return jsonify({"error":"Name must be a string"}),400
    name=name.strip()
    if not name or len(name) > 50:
        return jsonify({"error":"Name must be non empty and at most have 50 characters"}),400
    else:
        new_list={"id":next_id,"name":name}
        lists.append(new_list)
        next_id+=1
        return jsonify(new_list),201


if __name__ == '__main__':
    app.run(debug=True)
