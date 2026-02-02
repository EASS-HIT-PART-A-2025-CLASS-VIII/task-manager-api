#!/bin/bash
# Task Manager - Demo Script
# Shows the complete flow: API → Frontend → AI Feature → Worker Analytics

echo "🎬 Task Manager Demo Script"
echo "============================"
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}📋 Step 1: Starting Services${NC}"
echo "Running: docker compose up -d"
docker compose up -d
echo ""

echo -e "${YELLOW}⏳ Waiting for services to be ready...${NC}"
sleep 10

echo -e "${GREEN}✅ Services Status:${NC}"
docker compose ps
echo ""

echo -e "${BLUE}📋 Step 2: Checking API Health${NC}"
echo "Testing: http://localhost:8000/"
curl -s http://localhost:8000/ | head -n 1
echo ""

echo -e "${BLUE}📋 Step 3: Checking Redis Connection${NC}"
echo "Testing: Redis PING"
docker compose exec -T redis redis-cli PING
echo ""

echo -e "${BLUE}📋 Step 4: Worker Status${NC}"
echo "Recent worker logs:"
docker compose logs --tail=5 worker
echo ""

echo -e "${BLUE}📋 Step 5: Redis Analytics Data${NC}"
echo "Checking cached analytics:"
docker compose exec -T redis redis-cli KEYS "*"
echo ""

echo -e "${GREEN}✅ Demo Complete!${NC}"
echo ""
echo "📱 Access Points:"
echo "   • Frontend:  http://localhost:8501"
echo "   • API Docs:  http://localhost:8000/docs"
echo "   • API:       http://localhost:8000"
echo ""
echo "🧪 Try These Features:"
echo "   1. Create a task with AI description (Frontend)"
echo "   2. View API documentation (Swagger UI)"
echo "   3. Check worker analytics (redis-cli)"
echo ""
echo "🛑 To stop: docker compose down"