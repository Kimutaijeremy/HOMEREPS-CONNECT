#!/bin/bash

# Development startup script for Deliveroo Backend
echo "🚀 Starting Deliveroo Backend in Development Mode..."
cd /home/code-w/Documents/Moringa-projects/Phase-5/qqqqqq/deliveroo/backend

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Please create it with your database credentials."
    echo "📋 Example .env content:"
    echo "DATABASE_URL=postgresql://username:password@localhost:5432/deliveroo"
    echo "SECRET_KEY=your-secret-key-here"
    echo "GOOGLE_MAPS_API_KEY=your-google-maps-api-key"
    echo "SENDGRID_API_KEY=your-sendgrid-api-key"
    exit 1
fi

# Initialize database
echo "🗄️  Initializing database..."
python init_database.py

# Start the server
echo "🌟 Starting FastAPI server..."
echo "📱 API will be available at: http://localhost:8000"
echo "📚 API Documentation: http://localhost:8000/docs"
echo "🔄 Press Ctrl+C to stop the server"

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000