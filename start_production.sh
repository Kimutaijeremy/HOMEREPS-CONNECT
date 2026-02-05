#!/bin/bash

# Production startup script for Deliveroo
echo "🚀 Starting Deliveroo in Production Mode..."

# Check if environment variables are set
if [ ! -f "backend/.env" ]; then
    echo "❌ Backend .env file not found. Please create it from .env.production.template"
    exit 1
fi

if [ ! -f "frontend/.env" ]; then
    echo "❌ Frontend .env file not found. Please create it with REACT_APP_API_URL"
    exit 1
fi

# Start backend in production mode
echo "📦 Starting backend server..."
cd backend
export ENVIRONMENT=production
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4 &
BACKEND_PID=$!

# Build and serve frontend
echo "🎨 Building frontend..."
cd ../frontend
npm run build

echo "🌐 Starting frontend server..."
npx serve -s build -l 3000 &
FRONTEND_PID=$!

echo "✅ Deliveroo is running in production mode!"
echo "📱 Frontend: http://localhost:3000"
echo "🔧 Backend API: http://localhost:8000"
echo "📚 API Docs: Disabled in production"

# Wait for processes
wait $BACKEND_PID $FRONTEND_PID