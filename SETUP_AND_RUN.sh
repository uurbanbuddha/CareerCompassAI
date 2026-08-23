#!/bin/bash

echo "🚀 CareerCompass AI - Setup & Run Script"
echo "========================================="
echo ""

# Check if we're in the right directory
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo "❌ Error: Please run this script from the CareerCompassAI directory"
    exit 1
fi

echo "📋 Step 1: Setting up Backend..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -q -r requirements.txt

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚠️  No .env file found. Creating from template..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Edit backend/.env and add your ANTHROPIC_API_KEY"
    echo "   Get your API key from: https://console.anthropic.com"
    echo ""
    read -p "Press Enter after you've added your API key to continue..."
fi

# Create database if it doesn't exist
echo "Checking database..."
if ! psql -lqt | cut -d \| -f 1 | grep -qw careercompass; then
    echo "Creating database 'careercompass'..."
    createdb careercompass
    echo "✅ Database created"
else
    echo "✅ Database already exists"
fi

# Create tables
echo "Creating database tables..."
python3 -c "from app.database import engine, Base; from app import models; Base.metadata.create_all(engine)"
echo "✅ Tables created"

echo ""
echo "📋 Step 2: Setting up Frontend..."
cd ../frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Installing Node dependencies (this may take a few minutes)..."
    npm install
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "========================================="
echo "🚀 Starting CareerCompass AI..."
echo "========================================="
echo ""
echo "Backend API: http://localhost:8000"
echo "API Docs: http://localhost:8000/api/docs"
echo "Frontend: http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

# Start backend in background
cd ../backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!

# Start frontend in background
cd ../frontend
npm run dev &
FRONTEND_PID=$!

# Wait for Ctrl+C
trap "echo ''; echo 'Stopping servers...'; kill $BACKEND_PID $FRONTEND_PID; exit" INT

# Keep script running
wait
