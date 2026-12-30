from flask import Flask, request, jsonify, render_template,redirect,url_for
next_id = 6
next_item_id = 6

lists=[{"id":1,"name":"Groceries"},{"id":2,"name":"Work"},{"id":3,"name":"Personal"},{"id":4,"name":"College"},{"id":5,"name":"Chores"}]
items=[{"id":1,"list_id":1,"name":"Buy Milk","priority":"low","done":False},{"id":2,"list_id":1,"name":"Buy Eggs","priority":"medium","done":False},{"id":3,"list_id":2,"name":"Report","priority":"high","done":False},{"id":4,"list_id":4,"name":"Submit Assignment","priority":"high","done":False},{"id":5,"list_id":5,"name":"Do Laundry","priority":"medium","done":False}]

app = Flask(__name__)
def validate_list_name(name):
        if not isinstance(name, str):
            return None,"Name must be a string"
        name=name.strip()
        if not name or len(name) > 50:
            return None,"Name must be non empty and at most have 50 characters"
        return name,None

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
    name,error=validate_list_name(name)
    if error:
        return jsonify({"error":error}),400
    else:
        new_list={"id":next_id,"name":name}
        lists.append(new_list)
        next_id+=1
        return jsonify(new_list),201

@app.route('/lists/<int:list_id>',methods=['GET'])
def get_list(list_id):
    found_list=None
    for l in lists:
        if l["id"]==list_id:
            found_list=l
            break
    if found_list is None:
        return jsonify({"error":"List not found"}),404
    matched_items=[]
    for i in items:
        if i["list_id"]==list_id:
            matched_items.append(i)
    return jsonify({"list":found_list,"items":matched_items}),200

@app.route('/items/<int:item_id>/toggle',methods=['PATCH'])
def toggle_item(item_id):
    for i in items:
        if i["id"]==item_id:
            i["done"]=not i["done"]
            return jsonify(i),200
    return jsonify({"error":"Item not found"}),404

@app.route('/lists/new', methods=['POST'])
def new_list():
    global next_id
    name=request.form.get('name')
    name,error=validate_list_name(name)
    if error:
        return render_template('index.html',lists=lists,error=error),400
    else:
        new_list={"id":next_id,"name":name}
        lists.append(new_list)
        next_id+=1
        return redirect(url_for('greet'))

@app.route('/list/<int:list_id>',methods=['GET'])
def view_list(list_id):
    found_list=None
    for l in lists:
        if l["id"]==list_id:
            found_list=l
            break
    if found_list is None:
        return render_template('index.html',lists=lists,error="List not found"),404
    matched_items=[]
    for i in items:
        if i["list_id"]==list_id:
            matched_items.append(i)
    return render_template('list.html',list=found_list,items=matched_items),200
if __name__ == '__main__':
    app.run(debug=True)
