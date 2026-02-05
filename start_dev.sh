#!/bin/bash

# Development startup script for Deliveroo (Full Stack)
echo "🚀 Starting Deliveroo Full Stack Development Environment..."

# Function to check if port is in use
check_port() {
    if lsof -Pi :$1 -sTCP:LISTEN -t >/dev/null ; then
        echo "⚠️  Port $1 is already in use. Please stop the existing process."
        return 1
    fi
    return 0
}

# Check ports
check_port 8000 || exit 1
check_port 3000 || exit 1

# Start backend
echo "📦 Starting backend server..."
cd backend

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install backend dependencies
echo "📚 Installing backend dependencies..."
pip install -r requirements.txt

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚠️  Backend .env file not found. Please create it."
    exit 1
fi

# Initialize database
echo "🗄️  Initializing database..."
python init_database.py

# Start backend server in background
echo "🔧 Starting FastAPI server..."
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# Start frontend
echo "🎨 Starting frontend server..."
cd ../frontend

# Install frontend dependencies
echo "📚 Installing frontend dependencies..."
npm install

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚠️  Frontend .env file not found. Creating default..."
    echo "REACT_APP_API_URL=http://localhost:8000" > .env
fi

# Start frontend server in background
echo "🌐 Starting React development server..."
npm start &
FRONTEND_PID=$!

echo ""
echo "✅ Deliveroo development environment is running!"
echo "📱 Frontend: http://localhost:3000"
echo "🔧 Backend API: http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/docs"
echo ""
echo "Demo accounts:"
echo "👤 User: user@deliveroo.com / user123"
echo "👨‍💼 Admin: admin@deliveroo.com / admin123"
echo ""
echo "Press Ctrl+C to stop all servers"

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping servers..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo "✅ All servers stopped"
    exit 0
}

# Set trap to cleanup on exit
trap cleanup SIGINT SIGTERM

# Wait for processes
wait $BACKEND_PID $FRONTEND_PID