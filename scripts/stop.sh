#!/bin/bash

# DocuMind Stop Script
# This script stops the DocuMind application

set -e

echo "🛑 Stopping DocuMind Application..."

# Navigate to project root
cd "$(dirname "$0")/.."

# Stop all services
docker-compose down

echo "✅ DocuMind application stopped successfully!"
echo ""
echo "To start the application again, run:"
echo "  ./scripts/start.sh"
echo ""
echo "To remove all data (including database), run:"
echo "  docker-compose down -v"

