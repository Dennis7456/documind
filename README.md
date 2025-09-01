# DocuMind - Intelligent Document Processing Platform

![DocuMind Logo](https://via.placeholder.com/200x80/4F46E5/FFFFFF?text=DocuMind)

**Version:** 1.0.0  
**Author:** Manus AI  
**License:** MIT  

## Table of Contents

1. [Overview](#overview)
2. [Features](#features)
3. [Architecture](#architecture)
4. [Technology Stack](#technology-stack)
5. [Prerequisites](#prerequisites)
6. [Installation](#installation)
7. [Configuration](#configuration)
8. [Deployment](#deployment)
9. [API Documentation](#api-documentation)
10. [Database Schema](#database-schema)
11. [Development Guide](#development-guide)
12. [Free Deployment Platforms](#free-deployment-platforms)
13. [Troubleshooting](#troubleshooting)
14. [Contributing](#contributing)
15. [License](#license)

## Overview

DocuMind is an enterprise-grade, full-stack document processing platform that transforms static documents into intelligent, queryable knowledge bases. Built with modern web technologies, it combines the power of artificial intelligence, graph databases, and intuitive user interfaces to revolutionize how organizations interact with their document repositories.

The platform addresses the critical challenge faced by modern businesses: extracting meaningful insights from vast amounts of unstructured document data. Traditional document management systems simply store files, but DocuMind goes beyond storage to create intelligent connections between information, enabling users to ask natural language questions and receive accurate, contextual answers from their document collections.

At its core, DocuMind employs a sophisticated multi-layered architecture that processes documents through advanced natural language processing pipelines, extracts entities and relationships, and constructs dynamic knowledge graphs using Neo4j. This approach enables semantic search capabilities that understand context and meaning rather than relying solely on keyword matching.

The platform is designed with scalability and enterprise requirements in mind, featuring comprehensive user authentication, subscription management through Stripe integration, and a flexible pricing model that accommodates different organizational needs. Whether you're a small team processing research papers or a large enterprise managing thousands of technical documents, DocuMind scales to meet your requirements.

## Features

### Core Document Processing

DocuMind supports a comprehensive range of document formats including PDF, Microsoft Word (.doc, .docx), Excel spreadsheets (.xls, .xlsx), and plain text files. The platform's document processing engine automatically extracts text content, preserves document structure, and segments content into manageable chunks for optimal processing and retrieval.

The intelligent chunking algorithm considers document structure, semantic boundaries, and optimal chunk sizes to ensure that related information remains grouped together while maintaining processing efficiency. This approach significantly improves the accuracy of subsequent AI analysis and query responses.

### Advanced AI-Powered Analysis

The platform leverages state-of-the-art natural language processing models to perform entity extraction, relationship identification, and semantic analysis. The AI engine identifies key entities such as people, organizations, locations, dates, and domain-specific terms, then maps the relationships between these entities to create a comprehensive knowledge graph.

The AI processing pipeline includes multiple stages of analysis, from basic named entity recognition to complex relationship extraction and semantic understanding. This multi-layered approach ensures high accuracy in entity identification and relationship mapping, even in complex technical documents.

### Knowledge Graph Construction

Using Neo4j as the underlying graph database, DocuMind constructs dynamic knowledge graphs that represent the relationships between entities, concepts, and documents. This graph-based approach enables sophisticated querying capabilities that can traverse relationships and discover connections that might not be apparent through traditional search methods.

The knowledge graph structure allows for complex queries such as finding all documents that mention specific people in relation to particular projects, or identifying patterns across multiple documents that share common themes or entities. This capability is particularly valuable for research, compliance, and business intelligence applications.

### Natural Language Query Interface

Users can interact with their document collections using natural language questions, eliminating the need to learn complex query languages or search syntaxes. The platform's query processing engine translates natural language questions into appropriate graph database queries and returns results in human-readable formats.

The query interface supports various types of questions, from simple factual queries to complex analytical questions that require reasoning across multiple documents and relationships. The system provides not only direct answers but also relevant context and source citations to ensure transparency and verifiability.

### Subscription Management and Billing

DocuMind implements a comprehensive subscription management system powered by Stripe, offering flexible pricing tiers that scale with organizational needs. The platform tracks usage metrics including document uploads, query volumes, and storage requirements to ensure fair and transparent billing.

The subscription system includes automated billing, proration for plan changes, and comprehensive usage analytics that help organizations understand their document processing patterns and optimize their subscription plans accordingly.

### Enterprise Security and Authentication

The platform implements robust security measures including encrypted data storage, secure user authentication, email verification, and password recovery mechanisms. All sensitive data is encrypted both in transit and at rest, ensuring compliance with enterprise security requirements.

User management features include role-based access control, session management, and comprehensive audit logging to track user activities and ensure accountability in enterprise environments.

## Architecture

DocuMind follows a modern microservices architecture pattern that separates concerns and enables independent scaling of different system components. The architecture is designed for high availability, scalability, and maintainability while ensuring optimal performance across all system components.

### Frontend Architecture

The frontend is built as a single-page application (SPA) using React 18 with modern hooks and context patterns for state management. The application employs a component-based architecture that promotes reusability and maintainability while ensuring consistent user experience across all platform features.

The frontend architecture includes several key layers:

**Presentation Layer**: React components built with shadcn/ui and Tailwind CSS provide a modern, responsive user interface that adapts seamlessly to different screen sizes and devices. The component library ensures consistency while allowing for customization and theming.

**State Management Layer**: React Context API manages application state including user authentication, document management, notifications, and business logic. This approach provides centralized state management without the complexity of external state management libraries.

**Service Layer**: Custom hooks and service modules handle API communication, data transformation, and business logic, providing a clean separation between UI components and backend integration.

**Routing Layer**: React Router manages client-side routing and navigation, enabling a smooth single-page application experience with proper URL handling and browser history management.

### Backend Architecture

The backend follows a Flask-based microservices architecture with clear separation of concerns through blueprint-based modularization. This approach enables independent development and deployment of different functional areas while maintaining system cohesion.

**API Layer**: Flask blueprints organize endpoints by functional area (authentication, document processing, AI queries, payments) with comprehensive error handling and request validation.

**Business Logic Layer**: Service classes and utility modules implement core business logic including document processing, AI analysis, and subscription management, ensuring separation between API handling and business operations.

**Data Access Layer**: SQLAlchemy provides object-relational mapping for structured data while custom Neo4j clients handle graph database operations, enabling efficient data access patterns for different data types.

**Integration Layer**: External service integrations including Stripe for payments, email services for notifications, and AI model APIs are abstracted through dedicated service classes that handle authentication, error handling, and retry logic.

### Database Architecture

DocuMind employs a polyglot persistence approach, using different database technologies optimized for specific data types and access patterns:

**Relational Database (SQLite/PostgreSQL)**: Stores structured data including user accounts, subscription information, document metadata, and system configuration. The relational model ensures data consistency and supports complex queries for administrative and reporting functions.

**Graph Database (Neo4j)**: Manages the knowledge graph including entities, relationships, and document chunks. The graph model enables efficient traversal of complex relationships and supports sophisticated query patterns that would be difficult or impossible with relational databases.

**File Storage**: Document files are stored in the local filesystem with plans for cloud storage integration. The storage layer includes metadata tracking, access control, and backup capabilities to ensure data durability and security.

### AI Processing Pipeline

The AI processing pipeline implements a multi-stage approach to document analysis and knowledge extraction:

**Document Ingestion**: Uploaded documents are processed through format-specific parsers that extract text content while preserving structural information such as headings, paragraphs, and formatting.

**Text Preprocessing**: Extracted text undergoes cleaning, normalization, and segmentation to prepare it for AI analysis. This stage includes handling of special characters, encoding issues, and document structure preservation.

**Entity Extraction**: Natural language processing models identify and classify entities within the text, including named entities (people, organizations, locations) and domain-specific entities relevant to the document content.

**Relationship Extraction**: Advanced NLP techniques identify relationships between entities, creating the foundation for the knowledge graph structure. This stage includes both explicit relationships mentioned in the text and inferred relationships based on context and proximity.

**Knowledge Graph Construction**: Extracted entities and relationships are integrated into the Neo4j knowledge graph, with conflict resolution and entity disambiguation to ensure graph consistency and accuracy.

**Query Processing**: Natural language queries are processed through intent recognition, entity extraction, and query translation to generate appropriate graph database queries that return relevant results.

## Technology Stack

### Frontend Technologies

**React 18**: The latest version of React provides the foundation for the user interface, offering improved performance through concurrent features, automatic batching, and enhanced developer experience. React's component-based architecture enables modular development and efficient code reuse across the application.

**Vite**: Serves as the build tool and development server, providing fast hot module replacement, optimized builds, and excellent developer experience. Vite's ES module-based approach significantly reduces build times and improves development productivity.

**Tailwind CSS**: Provides utility-first CSS framework that enables rapid UI development while maintaining design consistency. Tailwind's approach reduces CSS bundle size and eliminates the need for custom CSS in most cases.

**shadcn/ui**: Offers a comprehensive component library built on top of Radix UI primitives, providing accessible, customizable components that maintain consistency across the application while allowing for design flexibility.

**Framer Motion**: Enables smooth animations and transitions that enhance user experience without compromising performance. The library provides declarative animation APIs that integrate seamlessly with React components.

**Lucide React**: Provides a comprehensive icon library with consistent styling and excellent performance characteristics. The library includes over 1000 icons optimized for web use.

**React Router**: Manages client-side routing and navigation, enabling single-page application behavior while maintaining proper URL structure and browser history support.

### Backend Technologies

**Flask 3.1**: Serves as the web framework foundation, providing a lightweight yet powerful platform for API development. Flask's modular architecture through blueprints enables organized code structure and independent feature development.

**SQLAlchemy 2.0**: Provides object-relational mapping and database abstraction, supporting multiple database backends while offering both high-level ORM features and low-level SQL access when needed.

**Neo4j 5.15**: Powers the knowledge graph database, offering high-performance graph operations, ACID transactions, and powerful query capabilities through the Cypher query language.

**Stripe API**: Handles payment processing, subscription management, and billing operations with enterprise-grade security and compliance. Stripe's comprehensive API supports complex billing scenarios and international payments.

**Flask-Login**: Manages user session handling and authentication state, providing secure session management with configurable security policies.

**Flask-Mail**: Enables email functionality for user verification, password recovery, and notification systems with support for multiple email providers and templates.

**Transformers**: Provides access to state-of-the-art natural language processing models for entity extraction, text classification, and semantic analysis.

**spaCy**: Offers industrial-strength natural language processing capabilities including tokenization, part-of-speech tagging, named entity recognition, and dependency parsing.

**LangChain**: Facilitates integration with large language models and provides tools for building AI-powered applications with document processing and question-answering capabilities.

### Infrastructure and DevOps

**Docker**: Containerizes all application components, ensuring consistent deployment across different environments and simplifying dependency management. Docker containers provide isolation, portability, and scalability for all system components.

**Docker Compose**: Orchestrates multi-container deployments, managing service dependencies, networking, and volume management for local development and testing environments.

**Nginx**: Serves as a reverse proxy and static file server for the frontend, providing high-performance content delivery, SSL termination, and load balancing capabilities.

**Python 3.11**: Provides the runtime environment for the backend services, offering improved performance, enhanced type hints, and better error messages compared to earlier Python versions.

**Node.js 20**: Powers the frontend build process and development tools, providing access to the npm ecosystem and modern JavaScript features.

### Development and Testing Tools

**ESLint**: Ensures code quality and consistency in the frontend codebase through configurable linting rules and automatic error detection.

**Prettier**: Maintains consistent code formatting across the project, reducing merge conflicts and improving code readability.

**Git**: Provides version control with comprehensive branching strategies and collaboration features for team development.

**pnpm**: Manages frontend dependencies with improved performance and disk space efficiency compared to traditional npm installations.

## Prerequisites

Before installing DocuMind, ensure your system meets the following requirements:

### System Requirements

**Operating System**: DocuMind supports deployment on Linux, macOS, and Windows systems. For production deployments, Linux-based systems are recommended for optimal performance and security.

**Memory**: Minimum 4GB RAM for development environments, 8GB+ recommended for production deployments. Memory requirements scale with document volume and concurrent user load.

**Storage**: Minimum 10GB available disk space for application files and initial document storage. Storage requirements grow with document volume and should be planned accordingly.

**Network**: Stable internet connection required for external service integrations including Stripe payments, email services, and AI model APIs.

### Software Dependencies

**Docker 20.10+**: Required for containerized deployment. Docker provides consistent runtime environments and simplifies dependency management across different deployment targets.

**Docker Compose 2.0+**: Necessary for multi-container orchestration during development and testing. Docker Compose manages service dependencies and networking configuration.

**Git 2.30+**: Required for source code management and deployment workflows. Git enables version control and collaboration features essential for development and maintenance.

**Node.js 18+**: Needed for frontend development and build processes. Node.js provides the runtime for development tools and build systems.

**Python 3.9+**: Required for backend development and AI processing components. Python 3.11+ is recommended for optimal performance and feature support.

### External Service Accounts

**Stripe Account**: Required for payment processing and subscription management. Both test and live API keys are needed for development and production environments respectively.

**Email Service Provider**: Necessary for user authentication emails and notifications. Supported providers include Gmail, SendGrid, and other SMTP-compatible services.

**OpenAI API (Optional)**: Enhances AI capabilities with access to advanced language models. While optional, OpenAI integration significantly improves query processing and response quality.

### Development Environment Setup

For development environments, additional tools enhance productivity and code quality:

**Code Editor**: Visual Studio Code with recommended extensions for Python, JavaScript, and Docker development provides optimal development experience.

**Database Tools**: Neo4j Desktop or browser-based tools for graph database management and query development.

**API Testing Tools**: Postman or similar tools for API endpoint testing and development workflow optimization.

## Installation

DocuMind offers multiple installation methods to accommodate different deployment scenarios and technical requirements. Choose the method that best fits your environment and expertise level.

### Quick Start with Docker (Recommended)

The Docker-based installation provides the fastest and most reliable setup process, handling all dependencies and configuration automatically.

**Step 1: Clone the Repository**

```bash
git clone https://github.com/your-organization/documind.git
cd documind
```

**Step 2: Configure Environment Variables**

```bash
cp .env.example .env
```

Edit the `.env` file with your specific configuration:

```env
# Stripe Configuration
STRIPE_SECRET_KEY=sk_test_your_stripe_secret_key_here
STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret_here

# Email Configuration
EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_app_password_here

# Neo4j Configuration (optional - defaults provided)
NEO4J_URI=bolt://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=password123
```

**Step 3: Build and Start Services**

```bash
# Build all Docker images
./scripts/build.sh

# Start all services
./scripts/start.sh
```

The application will be available at:
- Frontend: http://localhost
- Backend API: http://localhost:5000
- Neo4j Browser: http://localhost:7474

### Development Installation

For development environments, you may prefer to run services individually for easier debugging and faster iteration cycles.

**Step 1: Set Up Neo4j Database**

```bash
# Start only Neo4j in Docker
./scripts/dev.sh
```

**Step 2: Set Up Backend Development Environment**

```bash
cd research_app_backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export NEO4J_URI=bolt://localhost:7687
export NEO4J_USERNAME=neo4j
export NEO4J_PASSWORD=password123

# Start development server
python src/main.py
```

**Step 3: Set Up Frontend Development Environment**

```bash
cd documind-frontend

# Install dependencies
pnpm install

# Start development server
pnpm run dev
```

The development servers will be available at:
- Frontend: http://localhost:5173
- Backend: http://localhost:5000
- Neo4j: http://localhost:7474

### Manual Installation

For environments where Docker is not available or preferred, manual installation provides complete control over the deployment process.

**Step 1: Install System Dependencies**

Ubuntu/Debian:
```bash
sudo apt update
sudo apt install python3.11 python3.11-venv nodejs npm nginx postgresql
```

CentOS/RHEL:
```bash
sudo yum install python3.11 nodejs npm nginx postgresql-server
```

**Step 2: Install Neo4j**

Follow the official Neo4j installation guide for your operating system. Ensure Neo4j 5.15+ is installed and configured with the APOC plugin for enhanced functionality.

**Step 3: Configure Database**

```bash
# Start Neo4j service
sudo systemctl start neo4j
sudo systemctl enable neo4j

# Set initial password
cypher-shell -u neo4j -p neo4j
ALTER USER neo4j SET PASSWORD 'your_secure_password';
```

**Step 4: Install Application Dependencies**

```bash
# Backend dependencies
cd research_app_backend
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Frontend dependencies
cd ../documind-frontend
npm install -g pnpm
pnpm install
pnpm run build
```

**Step 5: Configure Web Server**

Configure Nginx to serve the frontend and proxy API requests to the backend. Example configuration is provided in the `nginx.conf` file.

## Configuration

DocuMind's configuration system provides flexibility for different deployment scenarios while maintaining security and ease of management.

### Environment Variables

The application uses environment variables for configuration, allowing secure management of sensitive information and easy deployment across different environments.

**Database Configuration**

```env
# Neo4j Graph Database
NEO4J_URI=bolt://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your_secure_password

# SQL Database (for production, consider PostgreSQL)
DATABASE_URL=sqlite:///app.db
# DATABASE_URL=postgresql://user:password@localhost/documind
```

**External Service Configuration**

```env
# Stripe Payment Processing
STRIPE_SECRET_KEY=sk_live_your_live_key_for_production
STRIPE_PUBLISHABLE_KEY=pk_live_your_publishable_key
STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret

# Email Service (Gmail example)
EMAIL_USER=your_app_email@gmail.com
EMAIL_PASS=your_app_specific_password
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=true

# OpenAI Integration (Optional)
OPENAI_API_KEY=sk-your_openai_api_key
```

**Application Configuration**

```env
# Flask Configuration
FLASK_ENV=production
SECRET_KEY=your_very_secure_secret_key_here

# File Upload Configuration
MAX_CONTENT_LENGTH=104857600  # 100MB in bytes
UPLOAD_FOLDER=/app/uploads

# Security Configuration
SESSION_COOKIE_SECURE=true
SESSION_COOKIE_HTTPONLY=true
SESSION_COOKIE_SAMESITE=Lax
```

### Stripe Configuration

Stripe integration requires careful configuration for both test and production environments.

**Test Environment Setup**

1. Create a Stripe account and navigate to the Dashboard
2. Switch to "Test mode" using the toggle in the left sidebar
3. Go to "Developers" > "API keys" and copy your test keys
4. Set up webhook endpoints pointing to your development server
5. Configure webhook events: `invoice.payment_succeeded`, `invoice.payment_failed`, `customer.subscription.updated`

**Production Environment Setup**

1. Complete Stripe account verification and business information
2. Switch to "Live mode" in the Stripe Dashboard
3. Generate live API keys and update environment variables
4. Configure production webhook endpoints with proper SSL certificates
5. Test payment flows thoroughly before going live

**Subscription Plan Configuration**

DocuMind includes default subscription plans that can be customized through the Stripe Dashboard:

- **Basic Plan**: Free tier with limited features for individual users
- **Pro Plan**: Monthly subscription for professionals and small teams
- **Enterprise Plan**: Advanced features for large organizations

Plans can be modified by updating the Stripe price IDs in the database or through the admin interface.

### Email Configuration

Email functionality supports multiple providers and authentication methods.

**Gmail Configuration**

For Gmail integration, use App Passwords rather than your regular password:

1. Enable 2-factor authentication on your Google account
2. Generate an App Password: Google Account > Security > App passwords
3. Use the generated password in the `EMAIL_PASS` environment variable

**SendGrid Configuration**

For production environments, SendGrid provides reliable email delivery:

```env
MAIL_SERVER=smtp.sendgrid.net
MAIL_PORT=587
MAIL_USE_TLS=true
EMAIL_USER=apikey
EMAIL_PASS=your_sendgrid_api_key
```

**Custom SMTP Configuration**

DocuMind supports any SMTP-compatible email provider:

```env
MAIL_SERVER=your_smtp_server.com
MAIL_PORT=587
MAIL_USE_TLS=true
EMAIL_USER=your_username
EMAIL_PASS=your_password
```

### Security Configuration

Security configuration ensures data protection and compliance with enterprise requirements.

**SSL/TLS Configuration**

For production deployments, SSL/TLS is mandatory:

```nginx
server {
    listen 443 ssl http2;
    server_name your-domain.com;
    
    ssl_certificate /path/to/your/certificate.crt;
    ssl_certificate_key /path/to/your/private.key;
    
    # Additional SSL configuration...
}
```

**CORS Configuration**

Cross-Origin Resource Sharing (CORS) settings control which domains can access your API:

```python
# For production, specify exact origins
CORS(app, origins=['https://your-frontend-domain.com'])

# For development, allow all origins
CORS(app, origins=['*'])
```

**Session Security**

Configure secure session handling for user authentication:

```env
SESSION_COOKIE_SECURE=true      # HTTPS only
SESSION_COOKIE_HTTPONLY=true    # No JavaScript access
SESSION_COOKIE_SAMESITE=Strict  # CSRF protection
SESSION_PERMANENT=false         # Session expires on browser close
```

## Deployment

DocuMind supports deployment across various platforms and environments, from local development to enterprise cloud infrastructure.




### Production Deployment with Docker

Production deployment using Docker provides scalability, reliability, and ease of management across different cloud platforms.

**Step 1: Prepare Production Environment**

```bash
# Clone repository on production server
git clone https://github.com/your-organization/documind.git
cd documind

# Copy and configure environment variables
cp .env.example .env
# Edit .env with production values
```

**Step 2: Configure Production Settings**

Update the `.env` file with production-specific values:

```env
# Use production Stripe keys
STRIPE_SECRET_KEY=sk_live_your_production_key
STRIPE_WEBHOOK_SECRET=whsec_your_production_webhook_secret

# Configure production email service
EMAIL_USER=noreply@yourdomain.com
EMAIL_PASS=your_production_email_password

# Use strong passwords for Neo4j
NEO4J_PASSWORD=your_very_secure_neo4j_password

# Set production Flask configuration
FLASK_ENV=production
SECRET_KEY=your_production_secret_key_minimum_32_characters
```

**Step 3: Deploy with Docker Compose**

```bash
# Build production images
docker-compose -f docker-compose.yml build

# Start services in production mode
docker-compose up -d

# Verify deployment
docker-compose ps
docker-compose logs
```

**Step 4: Configure Reverse Proxy**

For production deployments, configure a reverse proxy (Nginx) with SSL termination:

```nginx
server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;
    
    ssl_certificate /etc/ssl/certs/yourdomain.crt;
    ssl_certificate_key /etc/ssl/private/yourdomain.key;
    
    location / {
        proxy_pass http://localhost:80;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    location /api/ {
        proxy_pass http://localhost:5000/api/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Cloud Platform Deployment

DocuMind can be deployed on major cloud platforms with platform-specific optimizations and managed services.

**Amazon Web Services (AWS)**

AWS deployment leverages managed services for scalability and reliability:

1. **Compute**: Deploy on EC2 instances or use ECS for container orchestration
2. **Database**: Use Amazon Neptune for graph database or self-managed Neo4j on EC2
3. **Storage**: Utilize S3 for document storage with CloudFront for content delivery
4. **Load Balancing**: Application Load Balancer for high availability
5. **Security**: VPC, Security Groups, and IAM for comprehensive security

Example AWS deployment architecture:

```yaml
# docker-compose.aws.yml
version: '3.8'
services:
  backend:
    image: your-registry/documind-backend:latest
    environment:
      - NEO4J_URI=bolt://your-neptune-endpoint:7687
      - DATABASE_URL=postgresql://your-rds-endpoint/documind
    deploy:
      replicas: 3
      
  frontend:
    image: your-registry/documind-frontend:latest
    deploy:
      replicas: 2
```

**Google Cloud Platform (GCP)**

GCP deployment utilizes Google's managed services:

1. **Compute**: Google Kubernetes Engine (GKE) for container orchestration
2. **Database**: Cloud SQL for PostgreSQL and self-managed Neo4j on Compute Engine
3. **Storage**: Cloud Storage for documents with Cloud CDN
4. **Load Balancing**: Google Cloud Load Balancer
5. **Security**: VPC, Cloud IAM, and Cloud Security Command Center

**Microsoft Azure**

Azure deployment leverages Microsoft's cloud services:

1. **Compute**: Azure Container Instances or Azure Kubernetes Service
2. **Database**: Azure Database for PostgreSQL and Neo4j on Azure VMs
3. **Storage**: Azure Blob Storage with Azure CDN
4. **Load Balancing**: Azure Load Balancer or Application Gateway
5. **Security**: Azure Virtual Network and Azure Active Directory

### Kubernetes Deployment

For large-scale deployments, Kubernetes provides advanced orchestration capabilities.

**Step 1: Create Kubernetes Manifests**

```yaml
# k8s/namespace.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: documind

---
# k8s/configmap.yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: documind-config
  namespace: documind
data:
  NEO4J_URI: "bolt://neo4j:7687"
  FLASK_ENV: "production"

---
# k8s/secret.yaml
apiVersion: v1
kind: Secret
metadata:
  name: documind-secrets
  namespace: documind
type: Opaque
stringData:
  stripe-secret-key: "sk_live_your_key"
  neo4j-password: "your_password"
  email-password: "your_email_password"

---
# k8s/backend-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: documind-backend
  namespace: documind
spec:
  replicas: 3
  selector:
    matchLabels:
      app: documind-backend
  template:
    metadata:
      labels:
        app: documind-backend
    spec:
      containers:
      - name: backend
        image: documind/backend:latest
        ports:
        - containerPort: 5000
        envFrom:
        - configMapRef:
            name: documind-config
        - secretRef:
            name: documind-secrets
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"

---
# k8s/frontend-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: documind-frontend
  namespace: documind
spec:
  replicas: 2
  selector:
    matchLabels:
      app: documind-frontend
  template:
    metadata:
      labels:
        app: documind-frontend
    spec:
      containers:
      - name: frontend
        image: documind/frontend:latest
        ports:
        - containerPort: 80
        resources:
          requests:
            memory: "256Mi"
            cpu: "100m"
          limits:
            memory: "512Mi"
            cpu: "200m"

---
# k8s/services.yaml
apiVersion: v1
kind: Service
metadata:
  name: documind-backend-service
  namespace: documind
spec:
  selector:
    app: documind-backend
  ports:
  - port: 5000
    targetPort: 5000
  type: ClusterIP

---
apiVersion: v1
kind: Service
metadata:
  name: documind-frontend-service
  namespace: documind
spec:
  selector:
    app: documind-frontend
  ports:
  - port: 80
    targetPort: 80
  type: LoadBalancer
```

**Step 2: Deploy to Kubernetes**

```bash
# Apply all manifests
kubectl apply -f k8s/

# Check deployment status
kubectl get pods -n documind
kubectl get services -n documind

# View logs
kubectl logs -f deployment/documind-backend -n documind
```

### Monitoring and Logging

Production deployments require comprehensive monitoring and logging for operational visibility.

**Application Monitoring**

Implement health checks and metrics collection:

```python
# Add to Flask application
from flask import jsonify
import psutil
import time

@app.route('/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': time.time(),
        'version': '1.0.0',
        'services': {
            'database': check_database_connection(),
            'neo4j': check_neo4j_connection(),
            'stripe': check_stripe_connection()
        }
    })

@app.route('/metrics')
def metrics():
    return jsonify({
        'cpu_usage': psutil.cpu_percent(),
        'memory_usage': psutil.virtual_memory().percent,
        'disk_usage': psutil.disk_usage('/').percent,
        'active_connections': get_active_connections()
    })
```

**Logging Configuration**

Configure structured logging for better observability:

```python
import logging
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            'timestamp': datetime.utcnow().isoformat(),
            'level': record.levelname,
            'message': record.getMessage(),
            'module': record.module,
            'function': record.funcName,
            'line': record.lineno
        }
        return json.dumps(log_entry)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('/var/log/documind/app.log')
    ]
)

for handler in logging.root.handlers:
    handler.setFormatter(JSONFormatter())
```

**External Monitoring Integration**

Integrate with monitoring platforms for comprehensive observability:

```yaml
# Prometheus monitoring
version: '3.8'
services:
  prometheus:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      
  grafana:
    image: grafana/grafana
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
    volumes:
      - grafana-storage:/var/lib/grafana

volumes:
  grafana-storage:
```

## API Documentation

DocuMind provides a comprehensive RESTful API that enables integration with external systems and custom applications. The API follows OpenAPI 3.0 specifications and includes detailed documentation for all endpoints.

### Authentication Endpoints

The authentication system provides secure user registration, login, and session management capabilities.

**POST /api/auth/register**

Registers a new user account with email verification.

Request Body:
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "secure_password123"
}
```

Response (201 Created):
```json
{
  "message": "User registered successfully. Please check your email for verification.",
  "user_id": 123
}
```

**POST /api/auth/login**

Authenticates a user and returns an access token.

Request Body:
```json
{
  "email": "john@example.com",
  "password": "secure_password123"
}
```

Response (200 OK):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 123,
    "username": "john_doe",
    "email": "john@example.com",
    "verified": true
  }
}
```

**POST /api/auth/forgot-password**

Initiates password recovery process by sending reset email.

Request Body:
```json
{
  "email": "john@example.com"
}
```

Response (200 OK):
```json
{
  "message": "Password reset email sent successfully."
}
```

**POST /api/auth/reset-password**

Resets user password using verification token.

Request Body:
```json
{
  "token": "password_reset_token",
  "new_password": "new_secure_password123"
}
```

Response (200 OK):
```json
{
  "message": "Password reset successfully."
}
```

### Document Management Endpoints

Document management endpoints handle file uploads, processing, and metadata management.

**POST /api/documents/upload**

Uploads and processes a document file.

Request: Multipart form data with file attachment

Response (200 OK):
```json
{
  "message": "File uploaded and processed successfully",
  "filename": "research_paper.pdf",
  "document_id": 456,
  "chunks_count": 25,
  "processing_status": "completed"
}
```

**GET /api/documents/documents**

Retrieves list of user's uploaded documents.

Response (200 OK):
```json
{
  "documents": [
    {
      "id": 456,
      "filename": "research_paper.pdf",
      "original_filename": "Research Paper on AI.pdf",
      "file_type": ".pdf",
      "file_size": 2048576,
      "upload_date": "2024-01-15T10:30:00Z",
      "processing_status": "completed",
      "chunks_count": 25
    }
  ]
}
```

**GET /api/documents/documents/{document_id}**

Retrieves detailed information about a specific document.

Response (200 OK):
```json
{
  "document": {
    "id": 456,
    "filename": "research_paper.pdf",
    "original_filename": "Research Paper on AI.pdf",
    "file_type": ".pdf",
    "file_size": 2048576,
    "upload_date": "2024-01-15T10:30:00Z",
    "processing_status": "completed",
    "chunks_count": 25
  },
  "chunks": [
    {
      "id": 1,
      "chunk_index": 0,
      "content": "Introduction to Artificial Intelligence...",
      "created_at": "2024-01-15T10:35:00Z"
    }
  ]
}
```

**DELETE /api/documents/documents/{document_id}**

Deletes a document and all associated data.

Response (200 OK):
```json
{
  "message": "Document deleted successfully"
}
```

### AI Query Endpoints

AI query endpoints provide natural language processing and knowledge graph querying capabilities.

**POST /api/ai/query**

Processes natural language questions about uploaded documents.

Request Body:
```json
{
  "question": "What are the main findings about machine learning in my documents?",
  "document_ids": [456, 789]
}
```

Response (200 OK):
```json
{
  "question": "What are the main findings about machine learning in my documents?",
  "answer": "Based on your documents, the main findings about machine learning include improved accuracy in predictive models, reduced processing time through optimized algorithms, and enhanced user experience through personalized recommendations.",
  "cypher_query": "MATCH (d:Document)-[:HAS_CHUNK]->(c:Chunk)-[:CONTAINS_ENTITY]->(e:Entity) WHERE e.value CONTAINS 'machine learning' RETURN e, c LIMIT 10",
  "raw_results": [
    {
      "entity": "machine learning",
      "type": "Technology",
      "confidence": 0.95
    }
  ],
  "results_count": 15
}
```

**GET /api/ai/entities/{document_id}**

Retrieves all entities extracted from a specific document.

Response (200 OK):
```json
{
  "document_id": "456",
  "entities": [
    {
      "id": "entity_123",
      "type": "Person",
      "value": "John Smith",
      "confidence": 0.92,
      "source_chunk": "chunk_456_0"
    },
    {
      "id": "entity_124",
      "type": "Organization",
      "value": "MIT",
      "confidence": 0.88,
      "source_chunk": "chunk_456_2"
    }
  ],
  "count": 45
}
```

**POST /api/ai/search**

Searches across the knowledge graph for entities and relationships.

Request Body:
```json
{
  "search_term": "artificial intelligence",
  "entity_types": ["Technology", "Concept"]
}
```

Response (200 OK):
```json
{
  "search_term": "artificial intelligence",
  "results": [
    {
      "entity": {
        "id": "entity_ai_001",
        "type": "Technology",
        "value": "artificial intelligence",
        "confidence": 0.95
      },
      "labels": ["Technology", "Concept"]
    }
  ],
  "count": 12
}
```

### Payment and Subscription Endpoints

Payment endpoints manage subscription plans, billing, and payment methods through Stripe integration.

**GET /api/payment/plans**

Retrieves available subscription plans.

Response (200 OK):
```json
{
  "plans": [
    {
      "id": 1,
      "name": "Basic",
      "description": "Perfect for individuals getting started",
      "price": 0.0,
      "currency": "USD",
      "billing_interval": "month",
      "max_documents": 5,
      "max_queries_per_month": 50,
      "max_file_size_mb": 5,
      "is_active": true
    },
    {
      "id": 2,
      "name": "Pro",
      "description": "Ideal for professionals and small teams",
      "price": 29.99,
      "currency": "USD",
      "billing_interval": "month",
      "max_documents": 50,
      "max_queries_per_month": 500,
      "max_file_size_mb": 25,
      "is_active": true
    }
  ]
}
```

**POST /api/payment/create-subscription**

Creates a new subscription for the user.

Request Body:
```json
{
  "plan_id": 2,
  "payment_method_id": "pm_1234567890"
}
```

Response (200 OK):
```json
{
  "subscription_id": "sub_1234567890",
  "status": "active",
  "client_secret": "pi_1234567890_secret_abc123"
}
```

**GET /api/payment/subscription**

Retrieves current user's subscription details.

Response (200 OK):
```json
{
  "subscription": {
    "id": 1,
    "user_id": 123,
    "plan": {
      "id": 2,
      "name": "Pro",
      "price": 29.99,
      "max_documents": 50,
      "max_queries_per_month": 500
    },
    "status": "active",
    "current_period_start": "2024-01-01T00:00:00Z",
    "current_period_end": "2024-02-01T00:00:00Z",
    "documents_used": 12,
    "queries_used_this_month": 87,
    "usage_limits": {
      "max_documents": 50,
      "max_queries_per_month": 500,
      "max_file_size_mb": 25
    }
  }
}
```

**POST /api/payment/subscription/cancel**

Cancels the user's current subscription.

Response (200 OK):
```json
{
  "message": "Subscription canceled successfully"
}
```

### Error Handling

The API uses standard HTTP status codes and provides detailed error messages in a consistent format.

**Error Response Format:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request contains invalid parameters",
    "details": {
      "field": "email",
      "issue": "Invalid email format"
    }
  }
}
```

**Common HTTP Status Codes:**
- 200 OK: Request successful
- 201 Created: Resource created successfully
- 400 Bad Request: Invalid request parameters
- 401 Unauthorized: Authentication required
- 403 Forbidden: Insufficient permissions
- 404 Not Found: Resource not found
- 429 Too Many Requests: Rate limit exceeded
- 500 Internal Server Error: Server error

### Rate Limiting

API endpoints implement rate limiting to ensure fair usage and system stability:

- Authentication endpoints: 5 requests per minute per IP
- Document upload: 10 requests per hour per user
- AI query endpoints: Based on subscription plan limits
- General API endpoints: 100 requests per minute per user

Rate limit headers are included in all responses:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640995200
```

## Database Schema

DocuMind employs a hybrid database architecture combining relational and graph databases to optimize different types of data storage and retrieval patterns.

### Relational Database Schema (SQLite/PostgreSQL)

The relational database stores structured application data including user accounts, subscription information, and document metadata.

**Users Table**
```sql
CREATE TABLE user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    verified BOOLEAN DEFAULT FALSE,
    verification_token VARCHAR(255),
    reset_token VARCHAR(255),
    reset_token_expiry DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

The users table maintains core user account information with secure password hashing and email verification capabilities. The verification and reset tokens enable secure account activation and password recovery workflows.

**Documents Table**
```sql
CREATE TABLE document (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename VARCHAR(255) NOT NULL,
    original_filename VARCHAR(255) NOT NULL,
    file_type VARCHAR(50) NOT NULL,
    file_size INTEGER NOT NULL,
    upload_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    processing_status VARCHAR(50) DEFAULT 'pending',
    user_id INTEGER NOT NULL,
    chunks_count INTEGER DEFAULT 0,
    neo4j_document_id VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES user (id)
);
```

The documents table tracks uploaded files and their processing status. The neo4j_document_id field links relational records to corresponding graph database nodes, enabling efficient cross-database queries.

**Document Chunks Table**
```sql
CREATE TABLE document_chunk (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER NOT NULL,
    chunk_index INTEGER NOT NULL,
    content TEXT NOT NULL,
    neo4j_chunk_id VARCHAR(255),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (document_id) REFERENCES document (id)
);
```

Document chunks store segmented text content optimized for AI processing and retrieval. The chunk_index maintains document order while neo4j_chunk_id enables graph database integration.

**Subscription Plans Table**
```sql
CREATE TABLE subscription_plan (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'USD',
    billing_interval VARCHAR(20) DEFAULT 'month',
    max_documents INTEGER DEFAULT 10,
    max_queries_per_month INTEGER DEFAULT 100,
    max_file_size_mb INTEGER DEFAULT 10,
    stripe_price_id VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

Subscription plans define service tiers with usage limits and pricing information. The stripe_price_id links to Stripe's pricing configuration for seamless billing integration.

**User Subscriptions Table**
```sql
CREATE TABLE user_subscription (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    plan_id INTEGER NOT NULL,
    stripe_subscription_id VARCHAR(255),
    stripe_customer_id VARCHAR(255),
    status VARCHAR(50) DEFAULT 'active',
    current_period_start DATETIME,
    current_period_end DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    documents_used INTEGER DEFAULT 0,
    queries_used_this_month INTEGER DEFAULT 0,
    last_usage_reset DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES user (id),
    FOREIGN KEY (plan_id) REFERENCES subscription_plan (id)
);
```

User subscriptions track individual subscription states and usage metrics. The usage tracking fields enable real-time limit enforcement and billing accuracy.

**Payment Methods Table**
```sql
CREATE TABLE payment_method (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    stripe_payment_method_id VARCHAR(255) NOT NULL,
    card_brand VARCHAR(50),
    card_last4 VARCHAR(4),
    card_exp_month INTEGER,
    card_exp_year INTEGER,
    is_default BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES user (id)
);
```

Payment methods store tokenized payment information from Stripe, ensuring PCI compliance while enabling convenient payment processing.

### Graph Database Schema (Neo4j)

The Neo4j graph database stores the knowledge graph including entities, relationships, and document structure.

**Node Types**

**Document Nodes**
```cypher
CREATE (d:Document {
    id: "doc_123",
    filename: "research_paper.pdf",
    file_type: ".pdf",
    upload_date: "2024-01-15T10:30:00Z",
    status: "processed"
})
```

Document nodes represent uploaded files in the knowledge graph, serving as root nodes for document-specific entity networks.

**Chunk Nodes**
```cypher
CREATE (c:Chunk {
    id: "chunk_123_0",
    content: "Introduction to artificial intelligence and machine learning...",
    chunk_index: 0,
    document_id: "doc_123"
})
```

Chunk nodes contain segmented document content optimized for AI processing and semantic search. The hierarchical relationship with document nodes preserves document structure.

**Entity Nodes**

Entity nodes represent extracted concepts, people, organizations, and other meaningful elements:

```cypher
// Person entity
CREATE (p:Person:Entity {
    id: "person_john_smith",
    value: "John Smith",
    confidence: 0.92,
    first_mentioned: "chunk_123_0"
})

// Organization entity
CREATE (o:Organization:Entity {
    id: "org_mit",
    value: "MIT",
    confidence: 0.88,
    first_mentioned: "chunk_123_2"
})

// Technology entity
CREATE (t:Technology:Entity {
    id: "tech_ai",
    value: "artificial intelligence",
    confidence: 0.95,
    first_mentioned: "chunk_123_0"
})

// Concept entity
CREATE (c:Concept:Entity {
    id: "concept_ml",
    value: "machine learning",
    confidence: 0.90,
    first_mentioned: "chunk_123_1"
})
```

Entity nodes use multiple labels for flexible querying and classification. The confidence score indicates extraction accuracy while first_mentioned tracks entity origins.

**Relationship Types**

**Document Structure Relationships**
```cypher
// Document contains chunks
(d:Document)-[:HAS_CHUNK]->(c:Chunk)

// Chunks contain entities
(c:Chunk)-[:CONTAINS_ENTITY]->(e:Entity)

// Sequential chunk relationships
(c1:Chunk)-[:NEXT_CHUNK]->(c2:Chunk)
```

**Entity Relationships**
```cypher
// Person works at organization
(p:Person)-[:WORKS_AT]->(o:Organization)

// Person researches technology
(p:Person)-[:RESEARCHES]->(t:Technology)

// Technology relates to concept
(t:Technology)-[:RELATES_TO]->(c:Concept)

// Concept mentioned with concept
(c1:Concept)-[:MENTIONED_WITH]->(c2:Concept)

// Entity co-occurrence in chunks
(e1:Entity)-[:CO_OCCURS {chunk_id: "chunk_123_0", distance: 5}]->(e2:Entity)
```

Relationship types capture semantic connections between entities, enabling sophisticated query patterns and knowledge discovery.

**Index Configuration**

Neo4j indexes optimize query performance for common access patterns:

```cypher
// Entity value index for text search
CREATE INDEX entity_value_index FOR (e:Entity) ON (e.value)

// Document ID index for document queries
CREATE INDEX document_id_index FOR (d:Document) ON (d.id)

// Chunk content index for full-text search
CREATE FULLTEXT INDEX chunk_content_index FOR (c:Chunk) ON EACH [c.content]

// Composite index for entity type and confidence
CREATE INDEX entity_type_confidence_index FOR (e:Entity) ON (e.type, e.confidence)
```

### Data Relationships and Constraints

**Referential Integrity**

The hybrid database architecture maintains referential integrity across database boundaries through application-level constraints and validation:

```python
class DocumentService:
    def delete_document(self, document_id):
        # Delete from Neo4j first
        neo4j_client.delete_document_graph(document_id)
        
        # Then delete from relational database
        document = Document.query.get(document_id)
        DocumentChunk.query.filter_by(document_id=document_id).delete()
        db.session.delete(document)
        db.session.commit()
```

**Data Consistency**

Transaction boundaries ensure data consistency across operations:

```python
@db.session.transaction
def process_document(file_path, user_id):
    # Create document record
    document = Document(filename=filename, user_id=user_id)
    db.session.add(document)
    db.session.flush()  # Get document ID
    
    try:
        # Process with AI and create graph
        chunks = process_document_content(file_path)
        create_knowledge_graph(document.id, chunks)
        
        # Update document status
        document.processing_status = 'completed'
        db.session.commit()
        
    except Exception as e:
        db.session.rollback()
        cleanup_partial_processing(document.id)
        raise
```

**Performance Optimization**

Database performance is optimized through strategic indexing, query optimization, and caching:

```sql
-- Composite indexes for common query patterns
CREATE INDEX idx_user_documents ON document (user_id, processing_status);
CREATE INDEX idx_subscription_usage ON user_subscription (user_id, status, current_period_end);

-- Partial indexes for active records
CREATE INDEX idx_active_subscriptions ON user_subscription (user_id) WHERE status = 'active';
```

```cypher
// Neo4j query optimization with index hints
MATCH (d:Document {id: $document_id})-[:HAS_CHUNK]->(c:Chunk)
USING INDEX d:Document(id)
WHERE c.chunk_index >= $start_index AND c.chunk_index <= $end_index
RETURN c ORDER BY c.chunk_index
```

## Free Deployment Platforms

DocuMind can be deployed on various free platforms for development, testing, and small-scale production use. Each platform offers different capabilities and limitations that should be considered when choosing a deployment strategy.

### Heroku Deployment

Heroku provides a straightforward platform-as-a-service solution with excellent Docker support and managed add-ons for databases and other services.

**Prerequisites**
- Heroku CLI installed
- Docker installed locally
- Git repository with DocuMind code

**Step 1: Prepare Heroku Applications**

```bash
# Login to Heroku
heroku login

# Create applications for frontend and backend
heroku create documind-backend-app
heroku create documind-frontend-app

# Add Neo4j add-on to backend app
heroku addons:create graphenedb:dev-free -a documind-backend-app
```

**Step 2: Configure Environment Variables**

```bash
# Set backend environment variables
heroku config:set FLASK_ENV=production -a documind-backend-app
heroku config:set SECRET_KEY=your_secret_key_here -a documind-backend-app
heroku config:set STRIPE_SECRET_KEY=your_stripe_key -a documind-backend-app

# Neo4j configuration (automatically set by add-on)
# GRAPHENEDB_BOLT_URL will be automatically configured
```

**Step 3: Deploy Backend**

Create `heroku.yml` in the backend directory:

```yaml
# research_app_backend/heroku.yml
build:
  docker:
    web: Dockerfile
run:
  web: python -m flask run --host=0.0.0.0 --port=$PORT
```

Deploy the backend:

```bash
cd research_app_backend
heroku stack:set container -a documind-backend-app
git add .
git commit -m "Prepare for Heroku deployment"
git push heroku main
```

**Step 4: Deploy Frontend**

For the frontend, build locally and deploy static files:

```bash
cd documind-frontend
npm run build

# Create a simple Express server for serving static files
cat > server.js << 'EOF'
const express = require('express');
const path = require('path');
const app = express();
const port = process.env.PORT || 3000;

app.use(express.static(path.join(__dirname, 'dist')));

app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'dist', 'index.html'));
});

app.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
EOF

# Update package.json
npm install express
```

Deploy frontend:

```bash
heroku stack:set container -a documind-frontend-app
git add .
git commit -m "Add Express server for static files"
git push heroku main
```

**Heroku Limitations**
- Free tier has limited compute hours (550 hours/month)
- Applications sleep after 30 minutes of inactivity
- Limited storage for uploaded documents
- No persistent file system (files are lost on dyno restart)

### Railway Deployment

Railway offers modern deployment with excellent developer experience and generous free tiers.

**Step 1: Connect Repository**

1. Visit railway.app and sign up with GitHub
2. Create new project and connect your DocuMind repository
3. Railway will automatically detect Docker configuration

**Step 2: Configure Services**

Create `railway.toml` in project root:

```toml
[build]
builder = "dockerfile"
dockerfilePath = "research_app_backend/Dockerfile"

[deploy]
startCommand = "python -m flask run --host=0.0.0.0 --port=$PORT"
healthcheckPath = "/health"
healthcheckTimeout = 300
restartPolicyType = "on_failure"

[[services]]
name = "backend"
source = "research_app_backend"

[[services]]
name = "frontend"
source = "documind-frontend"

[[services]]
name = "neo4j"
image = "neo4j:5.15-community"
```

**Step 3: Set Environment Variables**

Configure environment variables in Railway dashboard:

```env
# Backend service
FLASK_ENV=production
SECRET_KEY=your_secret_key
STRIPE_SECRET_KEY=your_stripe_key
NEO4J_URI=neo4j://neo4j:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your_neo4j_password

# Neo4j service
NEO4J_AUTH=neo4j/your_neo4j_password
```

**Step 4: Deploy**

Railway automatically deploys on git push:

```bash
git add .
git commit -m "Configure Railway deployment"
git push origin main
```

**Railway Benefits**
- Automatic deployments from Git
- Built-in monitoring and logs
- Easy environment variable management
- Support for multiple services
- Generous free tier limits

### Render Deployment

Render provides free static site hosting and web services with automatic SSL and global CDN.

**Step 1: Create Render Services**

1. Sign up at render.com and connect GitHub repository
2. Create a Web Service for the backend
3. Create a Static Site for the frontend

**Step 2: Configure Backend Service**

Backend service configuration:

```yaml
# render.yaml
services:
  - type: web
    name: documind-backend
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: python -m flask run --host=0.0.0.0 --port=$PORT
    envVars:
      - key: FLASK_ENV
        value: production
      - key: SECRET_KEY
        generateValue: true
      - key: NEO4J_URI
        fromService:
          type: pserv
          name: neo4j
          property: connectionString

  - type: pserv
    name: neo4j
    env: docker
    dockerfilePath: ./neo4j/Dockerfile
    disk:
      name: neo4j-data
      mountPath: /data
      sizeGB: 1

  - type: web
    name: documind-frontend
    env: static
    buildCommand: npm install && npm run build
    staticPublishPath: ./dist
```

**Step 3: Configure Environment Variables**

Set environment variables in Render dashboard:

```env
STRIPE_SECRET_KEY=your_stripe_secret_key
EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_app_password
```

**Step 4: Deploy**

Render automatically deploys from connected repository. Monitor deployment in the Render dashboard.

**Render Benefits**
- Free SSL certificates
- Global CDN for static assets
- Automatic deployments
- Built-in monitoring
- PostgreSQL database included in free tier

### Vercel Deployment (Frontend Only)

Vercel excels at frontend deployment with excellent performance and developer experience.

**Step 1: Install Vercel CLI**

```bash
npm install -g vercel
```

**Step 2: Configure Vercel**

Create `vercel.json` in frontend directory:

```json
{
  "version": 2,
  "builds": [
    {
      "src": "package.json",
      "use": "@vercel/static-build",
      "config": {
        "distDir": "dist"
      }
    }
  ],
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "https://your-backend-url.com/api/$1"
    },
    {
      "src": "/(.*)",
      "dest": "/index.html"
    }
  ],
  "env": {
    "VITE_API_URL": "https://your-backend-url.com"
  }
}
```

**Step 3: Deploy**

```bash
cd documind-frontend
vercel --prod
```

**Vercel Benefits**
- Excellent performance with global edge network
- Automatic HTTPS
- Preview deployments for pull requests
- Built-in analytics
- Seamless integration with Git workflows

### DigitalOcean App Platform

DigitalOcean App Platform provides a balance between simplicity and control with competitive pricing.

**Step 1: Create App Specification**

Create `.do/app.yaml`:

```yaml
name: documind
services:
  - name: backend
    source_dir: research_app_backend
    github:
      repo: your-username/documind
      branch: main
    run_command: python -m flask run --host=0.0.0.0 --port=$PORT
    environment_slug: python
    instance_count: 1
    instance_size_slug: basic-xxs
    envs:
      - key: FLASK_ENV
        value: production
      - key: SECRET_KEY
        type: SECRET
        value: your_secret_key

  - name: frontend
    source_dir: documind-frontend
    github:
      repo: your-username/documind
      branch: main
    build_command: npm install && npm run build
    environment_slug: node-js
    instance_count: 1
    instance_size_slug: basic-xxs

databases:
  - name: neo4j
    engine: REDIS  # Use Redis as a substitute for development
    version: "6"
```

**Step 2: Deploy via CLI**

```bash
# Install doctl
curl -sL https://github.com/digitalocean/doctl/releases/download/v1.78.0/doctl-1.78.0-linux-amd64.tar.gz | tar -xzv
sudo mv doctl /usr/local/bin

# Authenticate and deploy
doctl auth init
doctl apps create .do/app.yaml
```

**DigitalOcean Benefits**
- Predictable pricing
- Managed databases
- Built-in monitoring
- Easy scaling
- Integration with DigitalOcean ecosystem

### Platform Comparison

| Platform | Free Tier | Database | SSL | CDN | Monitoring |
|----------|-----------|----------|-----|-----|------------|
| Heroku | 550 hours/month | Add-ons available | Yes | No | Basic |
| Railway | $5 credit/month | Included | Yes | No | Advanced |
| Render | 750 hours/month | PostgreSQL free | Yes | Yes | Good |
| Vercel | Unlimited static | External required | Yes | Yes | Advanced |
| DigitalOcean | $100 credit | Managed options | Yes | Yes | Good |

### Deployment Best Practices

**Environment Configuration**

Use environment-specific configuration files:

```javascript
// config/production.js
export default {
  apiUrl: process.env.VITE_API_URL || 'https://api.yourdomain.com',
  stripePublishableKey: process.env.VITE_STRIPE_PUBLISHABLE_KEY,
  enableAnalytics: true,
  logLevel: 'error'
}

// config/development.js
export default {
  apiUrl: 'http://localhost:5000',
  stripePublishableKey: 'pk_test_...',
  enableAnalytics: false,
  logLevel: 'debug'
}
```

**Security Considerations**

Implement security headers and HTTPS enforcement:

```javascript
// Add to Express server or Nginx configuration
app.use((req, res, next) => {
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('X-Frame-Options', 'DENY');
  res.setHeader('X-XSS-Protection', '1; mode=block');
  res.setHeader('Strict-Transport-Security', 'max-age=31536000; includeSubDomains');
  next();
});
```

**Performance Optimization**

Optimize builds for production deployment:

```javascript
// vite.config.js
export default {
  build: {
    rollupOptions: {
      output: {
        manualChunks: {
          vendor: ['react', 'react-dom'],
          ui: ['@radix-ui/react-dialog', '@radix-ui/react-dropdown-menu']
        }
      }
    },
    chunkSizeWarningLimit: 1000
  }
}
```

**Monitoring and Alerting**

Implement health checks and monitoring:

```python
# Add to Flask application
@app.route('/health')
def health_check():
    checks = {
        'database': check_database_health(),
        'neo4j': check_neo4j_health(),
        'stripe': check_stripe_health()
    }
    
    status = 'healthy' if all(checks.values()) else 'unhealthy'
    status_code = 200 if status == 'healthy' else 503
    
    return jsonify({
        'status': status,
        'checks': checks,
        'timestamp': datetime.utcnow().isoformat()
    }), status_code
```

These free deployment options provide excellent starting points for DocuMind deployment, with clear upgrade paths to paid tiers as usage grows. Choose the platform that best aligns with your technical requirements, team expertise, and scaling plans.

