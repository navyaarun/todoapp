from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor
import os

app = Flask(__name__)
# CORS(app)

DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_NAME = os.getenv('DB_NAME', 'todo_db')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD', 'password')

def get_db_connection():
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    return conn

@app.route('/api/todos', methods=['GET'])
def get_todos():
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute('SELECT * FROM todos ORDER BY id')
    todos = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(list(todos))

@app.route('/api/todos', methods=['POST'])
def create_todo():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO todos1 (title) VALUES (%s) RETURNING id, title, done, created_at',
                    (data['title'],))
    new_todo = cursor.fetchone()
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'id': new_todo[0], 'title': new_todo[1], 'done': new_todo[2], 'created_at': new_todo[3]}), 201

@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE todos SET done = %s WHERE id = %s',
                    (data['done'], todo_id))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'Todo updated successfully'})

@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM todos WHERE id = %s;', (todo_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'Todo deleted successfully'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)