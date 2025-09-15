# 🚀 Simple Todo API

A complete Python Flask API ready for instant deployment! Built for free cloud platforms like Railway, Render, and Vercel.

## ✨ Features

- **Complete REST API** with full CRUD operations
- **Beautiful web interface** for testing and documentation
- **Zero dependencies** on external databases
- **Production-ready** with error handling
- **Free deployment** compatible with all major platforms
- **Interactive documentation** built-in

## 🔥 Live Demo

Once deployed, your API will have:
- **📱 Web Interface**: `https://your-app.railway.app/`
- **📊 API Endpoints**: `https://your-app.railway.app/api/todos`
- **📈 Statistics**: `https://your-app.railway.app/api/stats`

## 🛠️ API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Web interface & documentation |
| GET | `/api/todos` | Get all todos |
| POST | `/api/todos` | Create new todo |
| GET | `/api/todos/{id}` | Get specific todo |
| PUT | `/api/todos/{id}` | Update todo |
| DELETE | `/api/todos/{id}` | Delete todo |
| GET | `/api/stats` | Get API statistics |
| GET | `/health` | Health check |

## 🚀 Deploy in 2 Minutes

### Option 1: Railway (Recommended)
1. Fork this repository
2. Go to [Railway](https://railway.app)
3. Sign up with GitHub (free)
4. Click "Deploy from GitHub repo"
5. Select this repository
6. ✅ **DONE!** Your API is live!

### Option 2: Render
1. Fork this repository
2. Go to [Render](https://render.com)
3. Sign up with GitHub (free)
4. Click "New" → "Web Service"
5. Connect this repository
6. ✅ **DONE!** Auto-deploys on push!

### Option 3: Vercel
```bash
npx vercel --prod
```

## 💻 Local Development

```bash
# Clone the repository
git clone https://github.com/yourusername/simple-todo-api.git
cd simple-todo-api

# Install dependencies
pip install -r requirements.txt

# Run locally
python app.py

# Open http://localhost:5000
```

## 🧪 Testing the API

### Using cURL
```bash
# Get all todos
curl https://your-app.railway.app/api/todos

# Create a new todo
curl -X POST https://your-app.railway.app/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Python", "description": "Complete Flask tutorial"}'

# Update a todo
curl -X PUT https://your-app.railway.app/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Get statistics
curl https://your-app.railway.app/api/stats
```

### Using the Web Interface
Just visit your deployed URL and use the built-in interface!

## 🎯 Example Responses

### Get All Todos
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "title": "Welcome to your Todo API!",
      "description": "This is a sample todo item",
      "completed": false,
      "created_at": "2025-01-15T10:00:00Z"
    }
  ],
  "count": 1
}
```

### Create Todo
```json
{
  "success": true,
  "data": {
    "id": 3,
    "title": "New Task",
    "description": "Task description",
    "completed": false,
    "created_at": "2025-01-15T12:00:00Z"
  },
  "message": "Todo created successfully"
}
```

### API Statistics
```json
{
  "success": true,
  "data": {
    "total_todos": 2,
    "completed_todos": 1,
    "pending_todos": 1,
    "completion_rate": "50.0%",
    "server_time": "2025-01-15T12:00:00Z",
    "api_version": "1.0.0"
  }
}
```

## 🔧 Configuration

### Environment Variables
- `PORT`: Server port (default: 5000)
- `ENVIRONMENT`: Set to "production" for production mode

### Platform-Specific Settings

**Railway**: Auto-detected, no configuration needed!
**Render**: Auto-detected, uses gunicorn automatically
**Vercel**: Add `vercel.json` for serverless configuration

## 📊 Features Included

- ✅ **REST API** with proper HTTP methods
- ✅ **Error handling** with meaningful messages
- ✅ **CORS support** for web applications
- ✅ **Production server** (gunicorn)
- ✅ **Health checks** for monitoring
- ✅ **Statistics endpoint** for analytics
- ✅ **Beautiful web interface** for testing
- ✅ **Mobile responsive** documentation
- ✅ **JSON validation** and error responses

## 🆓 Free Hosting Options

| Platform | Free Tier | Database | Custom Domain |
|----------|-----------|----------|---------------|
| Railway | 500hrs/month | PostgreSQL | ✅ Yes |
| Render | 750hrs/month | External | ✅ Yes |
| Vercel | 100GB/month | External | ✅ Yes |

## 🎉 What's Next?

After deployment, you can:
1. **Add authentication** with JWT tokens
2. **Connect a database** (PostgreSQL, MongoDB)
3. **Add file uploads** for todo attachments
4. **Build a frontend** (React, Vue, Angular)
5. **Add notifications** with webhooks
6. **Scale up** with paid tiers when needed

## 📝 License

MIT License - feel free to use this for any project!

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📞 Support

Having issues? Check out the platform documentation:
- [Railway Docs](https://docs.railway.app)
- [Render Docs](https://render.com/docs)
- [Vercel Docs](https://vercel.com/docs)

---

**🎊 Congratulations!** You now have a complete, production-ready API deployed for FREE!