# flask-todo-api
from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory todo storage
todos = []
counter = 1

# GET all todos
@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify({'todos': todos, 'total': len(todos)}), 200

# GET single todo
@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    return jsonify(todo), 200

# POST create todo
@app.route('/todos', methods=['POST'])
def create_todo():
    global counter
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    todo = {
        'id': counter,
        'title': data['title'],
        'description': data.get('description', ''),
        'completed': False
    }
    todos.append(todo)
    counter += 1
    return jsonify(todo), 201

# PUT update todo
@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    data = request.get_json()
    todo['title'] = data.get('title', todo['title'])
    todo['description'] = data.get('description', todo['description'])
    todo['completed'] = data.get('completed', todo['completed'])
    return jsonify(todo), 200

# DELETE todo
@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    global todos
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    todos = [t for t in todos if t['id'] != todo_id]
    return jsonify({'message': 'Todo deleted successfully'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
