from flask import Flask, request, jsonify, render_template,redirect,url_for
from db import get_db, init_db
next_id = 6
next_item_id = 6

lists=[{"id":1,"name":"Groceries"},{"id":2,"name":"Work"},{"id":3,"name":"Personal"},{"id":4,"name":"College"},{"id":5,"name":"Chores"}]
items=[{"id":1,"list_id":1,"name":"Buy Milk","priority":"low","done":False},{"id":2,"list_id":1,"name":"Buy Eggs","priority":"medium","done":False},{"id":3,"list_id":2,"name":"Report","priority":"high","done":False},{"id":4,"list_id":4,"name":"Submit Assignment","priority":"high","done":False},{"id":5,"list_id":5,"name":"Do Laundry","priority":"medium","done":False}]

app = Flask(__name__)
init_db()
def validate_list_name(name):
        if not isinstance(name, str):
            return None,"Name must be a string"
        name=name.strip()
        if not name or len(name) > 50:
            return None,"Name must be non empty and at most have 50 characters"
        return name,None

def count_completed_items(list_id):
    done_count,total_count=0,0
    for i in items:
        if i["list_id"]==list_id:
            total_count+=1
            if i["done"]:
                  done_count+=1
    return done_count,total_count
def get_lists_with_counts():
    lists_with_counts=[]
    for l in lists:
            done_count,total_count=count_completed_items(l["id"])
            lists_with_counts.append({"id":l["id"],"name":l["name"],"done_count":done_count,"total_count":total_count})
    return lists_with_counts
def find_list_by_id(list_id):
    for l in lists:
        if l["id"]==list_id:
            return l
    return None

@app.route('/')
def greet():
    conn=get_db()
    cursor=conn.cursor()
    cursor.execute('''SELECT l.id, l.name, COUNT(i.id) AS total_count,COALESCE(SUM(i.done),0) AS done_count
    FROM lists l
    LEFT JOIN items i ON l.id = i.list_id
    GROUP BY l.id, l.name''')
    rows=cursor.fetchall()
    conn.close()
    return render_template('index.html',lists=rows),200

@app.route('/lists', methods=['GET'])
def get_lists():
    return jsonify(get_lists_with_counts()),200

@app.route('/lists',methods=['POST'])
def create_list():
    data=request.get_json(silent=True)
    if not data:
        return jsonify({"error":"Invalid JSON"}),400
    name=data.get("name")
    name,error=validate_list_name(name)
    if error:
        return jsonify({"error":error}),400
    else:
        conn=get_db()
        cursor=conn.cursor()
        cursor.execute('''INSERT INTO lists (name) VALUES (?)''', (name,))
        new_id=cursor.lastrowid
        conn.commit()
        conn.close()
    return jsonify({"id": new_id, "name": name}),201
@app.route('/lists/<int:list_id>',methods=['GET'])
def get_list(list_id):
    found_list=find_list_by_id(list_id)
    if found_list is None:
        return jsonify({"error":"List not found"}),404
    matched_items=[]
    for i in items:
        if i["list_id"]==list_id:
            matched_items.append(i)
    done_count,total_count=count_completed_items(list_id)
    return jsonify({"list":found_list,"items":matched_items, "done_count": done_count, "total_count": total_count}),200

@app.route('/items/<int:item_id>/toggle',methods=['PATCH'])
def toggle_item(item_id):
    conn=get_db()
    cursor=conn.cursor()
    cursor.execute('''UPDATE items SET done = NOT done WHERE id = ?''', (item_id,))
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error":"Item not found"}),404
    conn.commit()
    conn.close()
    return jsonify({"message":"Item toggled successfully"}),200

@app.route('/lists/new', methods=['POST'])
def create_list_from_form():
    name=request.form.get('name')
    name,error=validate_list_name(name)
    if error:
        return render_template('index.html',lists=get_lists_with_counts(),error=error),400
    else:
        conn=get_db()
        cursor=conn.cursor()
        cursor.execute('''INSERT INTO lists (name) VALUES (?)''', (name,))
        new_id=cursor.lastrowid
        conn.commit()
        conn.close()
    return redirect(url_for('greet'))

@app.route('/list/<int:list_id>',methods=['GET'])
def view_list(list_id):
    found_list=find_list_by_id(list_id)
    if found_list is None:
        return render_template('index.html',lists=get_lists_with_counts(),error="List not found"),404
    matched_items=[]
    for i in items:
        if i["list_id"]==list_id:
            matched_items.append(i)
    done_count,total_count=count_completed_items(list_id)
    return render_template('list.html',list=found_list,items=matched_items,done_count=done_count,total_count=total_count),200
if __name__ == '__main__':
    app.run(debug=True)
