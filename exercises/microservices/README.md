# Lab 8: Event-Driven Microservices Architecture

## Objective
Use Codex to build a complete microservices system with multiple languages, message queues, and Docker orchestration.

**Time:** 90–120 minutes (Take-Home)

Work directly in `exercises/microservices/`, which already contains
`docker-compose.yml` and starter skeletons for `auth-service/`,
`order-service/`, `notification-service/`, and `analytics-service/`.

## System Overview

Build an e-commerce order processing system with:

1. **Auth Service** (Node.js/Express)
   - JWT authentication
   - User management
   - Role-based access control

2. **Order Service** (Python/FastAPI)
   - Order creation and management
   - Inventory checking
   - Payment processing integration

3. **Notification Service** (Go)
   - Email notifications
   - SMS alerts
   - Push notifications

4. **Analytics Service** (Java/Spring Boot)
   - Real-time metrics
   - Order analytics
   - Revenue reporting

## Architecture Components

### Message Queue
- RabbitMQ for event-driven communication
- Event sourcing pattern
- CQRS implementation

### Database Strategy
- Auth Service: PostgreSQL
- Order Service: PostgreSQL
- Notification Service: Redis
- Analytics Service: MongoDB

### API Gateway
- Kong or nginx
- Rate limiting
- Request routing
- Authentication

## Codex Prompts Progression

### Step 1: Project Structure
```
Create a microservices project structure with docker-compose,
including services for auth (Node.js), orders (Python),
notifications (Go), and analytics (Java Spring Boot)
```

### Step 2: Auth Service
```
Build Node.js auth service with Express, JWT, PostgreSQL,
user CRUD operations, login/logout, and refresh tokens
```

### Step 3: Order Service
```
Create Python FastAPI order service with async handlers,
PostgreSQL models, Pydantic schemas, and RabbitMQ integration
```

### Step 4: Notification Service
```
Implement Go notification service with RabbitMQ consumer,
email/SMS providers, template engine, and Redis caching
```

### Step 5: Analytics Service
```
Build Spring Boot analytics service with MongoDB,
real-time metrics collection, REST API, and WebSocket updates
```

### Step 6: Message Queue Setup
```
Configure RabbitMQ with exchanges, queues, and bindings
for order events, user events, and notification events
```

### Step 7: Docker Configuration
```
Create Docker configurations for all services with
multi-stage builds, health checks, and docker-compose orchestration
```

### Step 8: API Gateway
```
Setup nginx API gateway with routing rules, rate limiting,
JWT validation, and load balancing
```

### Step 9: Integration Tests
```
Create integration tests for the complete workflow:
user registration -> login -> create order -> receive notification
```

### Step 10: Monitoring & Logging
```
Add Prometheus metrics, Grafana dashboards, and
centralized logging with ELK stack
```

## Events & Messages

### Event Types
```json
{
  "UserRegistered": {
    "userId": "uuid",
    "email": "string",
    "timestamp": "ISO8601"
  },
  "OrderCreated": {
    "orderId": "uuid",
    "userId": "uuid",
    "items": [],
    "total": "number"
  },
  "PaymentProcessed": {
    "orderId": "uuid",
    "status": "success|failed",
    "amount": "number"
  },
  "NotificationSent": {
    "type": "email|sms|push",
    "recipient": "string",
    "status": "sent|failed"
  }
}
```

## Service Specifications

### Auth Service (Node.js)
```javascript
// Endpoints
POST   /api/auth/register
POST   /api/auth/login
POST   /api/auth/refresh
POST   /api/auth/logout
GET    /api/users/profile
PUT    /api/users/profile
DELETE /api/users/:id

// Technologies
- Express.js
- JavaScript
- pg
- jsonwebtoken
- bcrypt
- PostgreSQL
```

### Order Service (Python)
```python
# Endpoints
POST   /api/orders
GET    /api/orders
GET    /api/orders/{id}
PUT    /api/orders/{id}/status
DELETE /api/orders/{id}
POST   /api/orders/{id}/payment

# Technologies
- FastAPI
- SQLAlchemy
- Pydantic
- aio-pika (RabbitMQ)
- PostgreSQL
```

### Notification Service (Go)
```go
// Message Handlers
- HandleUserRegistered
- HandleOrderCreated
- HandlePaymentProcessed
- HandleOrderShipped

// Technologies
- Gin framework
- AMQP client
- Redis client
- SendGrid/Twilio
- Template engine
```

### Analytics Service (Java)
```java
// Endpoints
GET  /api/analytics/orders/daily
GET  /api/analytics/revenue/monthly
GET  /api/analytics/users/growth
WS   /api/analytics/realtime

// Technologies
- Spring Boot
- Spring Data MongoDB
- Spring AMQP
- WebSocket
- Micrometer
```

## Docker Compose Configuration

The starter `docker-compose.yml` provides infrastructure only (RabbitMQ, PostgreSQL, MongoDB, Redis). You'll use Codex to extend it with application services:

```yaml
# Target configuration (what you'll build toward)
services:
  # Infrastructure (provided in starter)
  rabbitmq:
    image: rabbitmq:3-management
  postgres:
    image: postgres:15
  mongodb:
    image: mongo:6
  redis:
    image: redis:7

  # Application services (you'll add these)
  auth-service:
    build: ./auth-service
    environment:
      - DATABASE_URL=postgresql://...
      - JWT_SECRET=...
      - RABBITMQ_URL=...

  order-service:
    build: ./order-service
    environment:
      - DATABASE_URL=postgresql://...
      - RABBITMQ_URL=...

  notification-service:
    build: ./notification-service
    environment:
      - REDIS_URL=...
      - RABBITMQ_URL=...

  analytics-service:
    build: ./analytics-service
    environment:
      - MONGODB_URL=...
      - RABBITMQ_URL=...

  nginx:
    build: ./nginx
    ports:
      - "80:80"
```

## Success Criteria

- [ ] All services running in Docker
- [ ] Services communicate via RabbitMQ
- [ ] API Gateway routing works
- [ ] Authentication flows correctly
- [ ] Orders trigger notifications
- [ ] Analytics updates in real-time
- [ ] Integration tests pass
- [ ] Monitoring dashboard works

## Advanced Challenges

1. Implement saga pattern for distributed transactions
2. Add circuit breakers for resilience
3. Implement distributed tracing with Jaeger
4. Add service mesh with Istio
5. Deploy to Kubernetes

## Testing the System

```bash
# Start infrastructure services
docker compose up -d

# Install dependencies in each service
cd auth-service && npm install && cd ..
cd order-service && pip install -r requirements.txt && cd ..
cd notification-service && go mod download && go test ./... && cd ..
cd analytics-service && mvn test && cd ..

# Check the infrastructure services
docker compose ps

# Create a user
curl -X POST http://localhost/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"Test123!"}'

# Create an order
curl -X POST http://localhost/api/orders \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"productId":"123","quantity":2}]}'

# Check analytics
curl http://localhost/api/analytics/orders/daily

# View logs
docker compose logs -f

# Stop services
docker compose down
```

## Monitoring URLs

- RabbitMQ Management: http://localhost:15672
- Additional monitoring URLs only exist after you add the optional monitoring stack
