#!/bin/bash

# DocuMind Start Script
# This script starts the DocuMind application in production mode

set -e

echo "🚀 Starting DocuMind Application..."

# Navigate to project root
cd "$(dirname "$0")/.."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from .env.example..."
    cp .env.example .env
    echo "📝 Please edit .env file with your configuration before running again."
    exit 1
fi

# Start all services
echo "🐳 Starting Docker containers..."
docker-compose up -d

echo "⏳ Waiting for services to be ready..."
sleep 10

# Check service health
echo "🔍 Checking service health..."

# Check Neo4j
if curl -f http://localhost:7474 > /dev/null 2>&1; then
    echo "✅ Neo4j is running"
else
    echo "❌ Neo4j is not responding"
fi

# Check Backend
if curl -f http://localhost:5000 > /dev/null 2>&1; then
    echo "✅ Backend is running"
else
    echo "❌ Backend is not responding"
fi

# Check Frontend
if curl -f http://localhost > /dev/null 2>&1; then
    echo "✅ Frontend is running"
else
    echo "❌ Frontend is not responding"
fi

echo ""
echo "🎉 DocuMind is now running!"
echo ""
echo "📱 Frontend: http://localhost"
echo "🔧 Backend API: http://localhost:5000"
echo "🗄️  Neo4j Browser: http://localhost:7474"
echo ""
echo "To stop the application, run:"
echo "  ./scripts/stop.sh"
echo ""
echo "To view logs, run:"
echo "  docker-compose logs -f"

