from flask import Flask, request, jsonify
from flask_swagger_ui import get_swaggerui_blueprint
from models import Task, InnerTask
from services import TaskService
from utils.logger import setup_logger
import os

app = Flask(__name__)
logger = setup_logger()

# Swagger configuration
SWAGGER_URL = '/api/docs'
API_URL = '/static/swagger.json'
swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={
        'app_name': "Todo List API"
    }
)
app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

task_service = TaskService()

@app.route('/tasks', methods=['GET'])
def get_all_tasks():
    """
    Get all tasks
    ---
    responses:
      200:
        description: A list of all tasks
    """
    tasks = task_service.get_all_tasks()
    return jsonify(tasks), 200

@app.route('/tasks', methods=['POST'])
def add_task():
    """
    Add a new task
    ---
    parameters:
      - in: body
        name: task
        description: The task to create
        schema:
          type: object
          required:
            - text
          properties:
            text:
              type: string
    responses:
      201:
        description: Created task
      400:
        description: Invalid input
    """
    data = request.json
    if not data or 'text' not in data:
        return jsonify({"error": "Invalid input"}), 400
    
    task = Task(text=data['text'])
    created_task = task_service.add_task(task)
    return jsonify(created_task), 201

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """
    Delete a task
    ---
    parameters:
      - in: path
        name: task_id
        type: integer
        required: true
        description: The ID of the task to delete
    responses:
      204:
        description: Task deleted
      404:
        description: Task not found
    """
    if task_service.delete_task(task_id):
        return '', 204
    return jsonify({"error": "Task not found"}), 404

@app.route('/tasks/<int:task_id>/toggle', methods=['PUT'])
def toggle_task(task_id):
    """
    Toggle task completion status
    ---
    parameters:
      - in: path
        name: task_id
        type: integer
        required: true
        description: The ID of the task to toggle
    responses:
      200:
        description: Task toggled
      404:
        description: Task not found
    """
    updated_task = task_service.toggle_task(task_id)
    if updated_task:
        return jsonify(updated_task), 200
    return jsonify({"error": "Task not found"}), 404

@app.route('/tasks/<int:task_id>/inner', methods=['POST'])
def add_inner_task(task_id):
    """
    Add an inner task to a main task
    ---
    parameters:
      - in: path
        name: task_id
        type: integer
        required: true
        description: The ID of the main task
      - in: body
        name: inner_task
        description: The inner task to create
        schema:
          type: object
          required:
            - text
          properties:
            text:
              type: string
    responses:
      201:
        description: Created inner task
      400:
        description: Invalid input
      404:
        description: Main task not found
    """
    data = request.json
    if not data or 'text' not in data:
        return jsonify({"error": "Invalid input"}), 400
    
    inner_task = InnerTask(text=data['text'])
    created_inner_task = task_service.add_inner_task(task_id, inner_task)
    if created_inner_task:
        return jsonify(created_inner_task), 201
    return jsonify({"error": "Main task not found"}), 404

@app.route('/tasks/<int:task_id>/inner/<int:inner_task_id>', methods=['DELETE'])
def delete_inner_task(task_id, inner_task_id):
    """
    Delete an inner task
    ---
    parameters:
      - in: path
        name: task_id
        type: integer
        required: true
        description: The ID of the main task
      - in: path
        name: inner_task_id
        type: integer
        required: true
        description: The ID of the inner task to delete
    responses:
      204:
        description: Inner task deleted
      404:
        description: Task or inner task not found
    """
    if task_service.delete_inner_task(task_id, inner_task_id):
        return '', 204
    return jsonify({"error": "Task or inner task not found"}), 404

@app.route('/tasks/<int:task_id>/inner/<int:inner_task_id>/toggle', methods=['PUT'])
def toggle_inner_task(task_id, inner_task_id):
    """
    Toggle inner task completion status
    ---
    parameters:
      - in: path
        name: task_id
        type: integer
        required: true
        description: The ID of the main task
      - in: path
        name: inner_task_id
        type: integer
        required: true
        description: The ID of the inner task to toggle
    responses:
      200:
        description: Inner task toggled
      404:
        description: Task or inner task not found
    """
    updated_inner_task = task_service.toggle_inner_task(task_id, inner_task_id)
    if updated_inner_task:
        return jsonify(updated_inner_task), 200
    return jsonify({"error": "Task or inner task not found"}), 404

@app.route('/tasks/delete_all', methods=['DELETE'])
def delete_all_tasks():
    """
    Delete all tasks
    ---
    responses:
      204:
        description: All tasks deleted
    """
    task_service.delete_all_tasks()
    return '', 204

if __name__ == '__main__':
    app.run(debug=True)