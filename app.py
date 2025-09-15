from flask import Flask, jsonify, request, render_template_string
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# In-memory storage (perfect for free deployment)
todos = [
    {
        "id": 1,
        "title": "Welcome to your Todo API!",
        "description": "This is a sample todo item",
        "completed": False,
        "created_at": "2025-01-15T10:00:00Z"
    },
    {
        "id": 2,
        "title": "Deploy to Railway/Render",
        "description": "Deploy this API to a free cloud platform",
        "completed": True,
        "created_at": "2025-01-15T10:05:00Z"
    }
]

# Simple HTML interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Todo API</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh; 
            padding: 20px;
        }
        .container { 
            max-width: 800px; 
            margin: 0 auto; 
            background: white; 
            border-radius: 10px; 
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        .header { 
            background: #2c3e50; 
            color: white; 
            padding: 30px; 
            text-align: center; 
        }
        .header h1 { font-size: 2.5em; margin-bottom: 10px; }
        .content { padding: 30px; }
        .endpoint { 
            background: #f8f9fa; 
            border-left: 4px solid #007bff; 
            margin: 15px 0; 
            padding: 15px; 
            border-radius: 5px;
        }
        .method { 
            display: inline-block; 
            padding: 5px 10px; 
            border-radius: 3px; 
            color: white; 
            font-weight: bold; 
            margin-right: 10px; 
        }
        .get { background: #28a745; }
        .post { background: #007bff; }
        .put { background: #ffc107; color: #212529; }
        .delete { background: #dc3545; }
        .url { 
            font-family: monospace; 
            background: #e9ecef; 
            padding: 5px 8px; 
            border-radius: 3px; 
            color: #495057; 
        }
        .description { 
            margin-top: 8px; 
            color: #6c757d; 
        }
        .status { 
            text-align: center; 
            padding: 20px; 
            background: #d4edda; 
            color: #155724; 
            border-radius: 5px; 
            margin-bottom: 20px; 
        }
        .footer { 
            text-align: center; 
            padding: 20px; 
            background: #f8f9fa; 
            color: #6c757d; 
        }
        .btn { 
            display: inline-block; 
            padding: 10px 20px; 
            background: #007bff; 
            color: white; 
            text-decoration: none; 
            border-radius: 5px; 
            margin: 5px; 
            transition: background 0.3s; 
        }
        .btn:hover { background: #0056b3; }
        .json-example { 
            background: #2d3748; 
            color: #a0aec0; 
            padding: 15px; 
            border-radius: 5px; 
            font-family: monospace; 
            margin: 10px 0; 
            overflow-x: auto; 
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 Todo API</h1>
            <p>Your Python Flask API is live and ready!</p>
        </div>
        
        <div class="content">
            <div class="status">
                <strong>✅ API Status: ONLINE</strong><br>
                Server Time: {{ current_time }}<br>
                Total Todos: {{ todo_count }}
            </div>

            <h2>📋 Available Endpoints</h2>
            
            <div class="endpoint">
                <span class="method get">GET</span>
                <span class="url">/</span>
                <div class="description">This welcome page and API documentation</div>
            </div>

            <div class="endpoint">
                <span class="method get">GET</span>
                <span class="url">/api/todos</span>
                <div class="description">Get all todos</div>
                <div class="json-example">
Response: {
  "success": true,
  "data": [...todos],
  "count": 2
}</div>
            </div>

            <div class="endpoint">
                <span class="method post">POST</span>
                <span class="url">/api/todos</span>
                <div class="description">Create a new todo</div>
                <div class="json-example">
Body: {
  "title": "New Todo",
  "description": "Todo description"
}
                </div>
            </div>

            <div class="endpoint">
                <span class="method get">GET</span>
                <span class="url">/api/todos/{id}</span>
                <div class="description">Get a specific todo by ID</div>
            </div>

            <div class="endpoint">
                <span class="method put">PUT</span>
                <span class="url">/api/todos/{id}</span>
                <div class="description">Update a todo (mark as completed, edit title, etc.)</div>
                <div class="json-example">
Body: {
  "title": "Updated Title",
  "completed": true
}
                </div>
            </div>

            <div class="endpoint">
                <span class="method delete">DELETE</span>
                <span class="url">/api/todos/{id}</span>
                <div class="description">Delete a specific todo</div>
            </div>

            <div class="endpoint">
                <span class="method get">GET</span>
                <span class="url">/api/stats</span>
                <div class="description">Get API statistics (total, completed, pending todos)</div>
            </div>

            <h2>🧪 Quick Test</h2>
            <p>Try these URLs in your browser:</p>
            <a href="/api/todos" class="btn">View All Todos</a>
            <a href="/api/todos/1" class="btn">View Todo #1</a>
            <a href="/api/stats" class="btn">View Stats</a>

            <h2>🔧 Example Usage</h2>
            <div class="json-example">
# Get all todos
curl {{ base_url }}/api/todos

# Create a new todo
curl -X POST {{ base_url }}/api/todos \\
  -H "Content-Type: application/json" \\
  -d '{"title": "Learn Python", "description": "Complete Flask tutorial"}'

# Mark todo as completed
curl -X PUT {{ base_url }}/api/todos/1 \\
  -H "Content-Type: application/json" \\
  -d '{"completed": true}'
            </div>
        </div>

        <div class="footer">
            <p>🎉 <strong>Congratulations!</strong> Your Python API is successfully deployed!</p>
            <p>Built with Flask • Deployed for FREE • Ready for production</p>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    """Welcome page with API documentation"""
    return render_template_string(
        HTML_TEMPLATE, 
        current_time=datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC'),
        todo_count=len(todos),
        base_url=request.base_url.rstrip('/')
    )

@app.route('/api/todos', methods=['GET'])
def get_todos():
    """Get all todos"""
    return jsonify({
        'success': True,
        'data': todos,
        'count': len(todos)
    })

@app.route('/api/todos', methods=['POST'])
def create_todo():
    """Create a new todo"""
    try:
        data = request.get_json()
        
        if not data or 'title' not in data:
            return jsonify({'error': 'Title is required'}), 400
        
        new_todo = {
            'id': len(todos) + 1,
            'title': data['title'],
            'description': data.get('description', ''),
            'completed': False,
            'created_at': datetime.utcnow().isoformat() + 'Z'
        }
        
        todos.append(new_todo)
        
        return jsonify({
            'success': True,
            'data': new_todo,
            'message': 'Todo created successfully'
        }), 201
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Get a specific todo by ID"""
    todo = next((todo for todo in todos if todo['id'] == todo_id), None)
    
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    
    return jsonify({
        'success': True,
        'data': todo
    })

@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update a specific todo"""
    try:
        data = request.get_json()
        todo = next((todo for todo in todos if todo['id'] == todo_id), None)
        
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404
        
        # Update fields
        if 'title' in data:
            todo['title'] = data['title']
        if 'description' in data:
            todo['description'] = data['description']
        if 'completed' in data:
            todo['completed'] = bool(data['completed'])
        
        todo['updated_at'] = datetime.utcnow().isoformat() + 'Z'
        
        return jsonify({
            'success': True,
            'data': todo,
            'message': 'Todo updated successfully'
        })
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a specific todo"""
    global todos
    todo = next((todo for todo in todos if todo['id'] == todo_id), None)
    
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    
    todos = [t for t in todos if t['id'] != todo_id]
    
    return jsonify({
        'success': True,
        'message': 'Todo deleted successfully',
        'deleted_todo': todo
    })

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get API statistics"""
    completed = len([t for t in todos if t['completed']])
    pending = len(todos) - completed
    
    return jsonify({
        'success': True,
        'data': {
            'total_todos': len(todos),
            'completed_todos': completed,
            'pending_todos': pending,
            'completion_rate': f"{(completed/len(todos)*100):.1f}%" if todos else "0%",
            'server_time': datetime.utcnow().isoformat() + 'Z',
            'api_version': '1.0.0'
        }
    })

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Todo API is running perfectly!',
        'timestamp': datetime.utcnow().isoformat() + 'Z',
        'uptime': 'Ready to serve requests'
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Endpoint not found',
        'message': 'Check the API documentation at /',
        'available_endpoints': ['/api/todos', '/api/stats', '/health']
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('ENVIRONMENT') != 'production'
    app.run(host='0.0.0.0', port=port, debug=debug_mode)