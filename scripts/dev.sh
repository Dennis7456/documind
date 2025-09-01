#!/bin/bash

# DocuMind Development Script
# This script starts the DocuMind application in development mode

set -e

echo "🚀 Starting DocuMind in Development Mode..."

# Navigate to project root
cd "$(dirname "$0")/.."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from .env.example..."
    cp .env.example .env
    echo "📝 Please edit .env file with your configuration."
fi

# Start only Neo4j in Docker
echo "🐳 Starting Neo4j database..."
docker-compose up -d neo4j

echo "⏳ Waiting for Neo4j to be ready..."
sleep 10

# Check Neo4j health
if curl -f http://localhost:7474 > /dev/null 2>&1; then
    echo "✅ Neo4j is running"
else
    echo "❌ Neo4j is not responding"
    exit 1
fi

echo ""
echo "🎉 Development environment is ready!"
echo ""
echo "🗄️  Neo4j Browser: http://localhost:7474"
echo "   Username: neo4j"
echo "   Password: password123"
echo ""
echo "To start the backend in development mode:"
echo "  cd research_app_backend"
echo "  source venv/bin/activate"
echo "  python src/main.py"
echo ""
echo "To start the frontend in development mode:"
echo "  cd documind-frontend"
echo "  pnpm run dev"
echo ""
echo "To stop Neo4j:"
echo "  docker-compose stop neo4j"

