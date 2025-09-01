#!/bin/bash

# DocuMind Build Script
# This script builds all Docker images for the DocuMind application

set -e

echo "🚀 Building DocuMind Application..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Navigate to project root
cd "$(dirname "$0")/.."

echo "📦 Building Docker images..."

# Build all services
docker-compose build --no-cache

echo "✅ Build completed successfully!"
echo ""
echo "To start the application, run:"
echo "  ./scripts/start.sh"
echo ""
echo "To start in development mode, run:"
echo "  ./scripts/dev.sh"

