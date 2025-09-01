# DocuMind API Documentation

## Overview

The DocuMind API provides comprehensive endpoints for document processing, AI-powered querying, user management, and subscription handling. This RESTful API follows OpenAPI 3.0 specifications and supports JSON request/response formats.

**Base URL**: `https://api.yourdomain.com` (Production) or `http://localhost:5000` (Development)

**API Version**: v1

**Authentication**: Bearer token authentication for protected endpoints

## Authentication

### Register User

**Endpoint**: `POST /api/auth/register`

**Description**: Creates a new user account with email verification.

**Request Body**:
```json
{
  "username": "string (required, 3-80 characters)",
  "email": "string (required, valid email format)",
  "password": "string (required, minimum 8 characters)"
}
```

**Response (201 Created)**:
```json
{
  "message": "User registered successfully. Please check your email for verification.",
  "user_id": 123
}
```

**Response (400 Bad Request)**:
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Username already exists",
    "details": {
      "field": "username",
      "issue": "This username is already taken"
    }
  }
}
```

### Login User

**Endpoint**: `POST /api/auth/login`

**Description**: Authenticates a user and returns an access token.

**Request Body**:
```json
{
  "email": "string (required)",
  "password": "string (required)"
}
```

**Response (200 OK)**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600,
  "user": {
    "id": 123,
    "username": "john_doe",
    "email": "john@example.com",
    "verified": true,
    "created_at": "2024-01-15T10:30:00Z"
  }
}
```

**Response (401 Unauthorized)**:
```json
{
  "error": {
    "code": "AUTHENTICATION_FAILED",
    "message": "Invalid email or password"
  }
}
```

### Verify Email

**Endpoint**: `POST /api/auth/verify-email`

**Description**: Verifies user email address using verification token.

**Request Body**:
```json
{
  "token": "string (required, verification token from email)"
}
```

**Response (200 OK)**:
```json
{
  "message": "Email verified successfully"
}
```

### Forgot Password

**Endpoint**: `POST /api/auth/forgot-password`

**Description**: Initiates password recovery process by sending reset email.

**Request Body**:
```json
{
  "email": "string (required, registered email address)"
}
```

**Response (200 OK)**:
```json
{
  "message": "Password reset email sent successfully"
}
```

### Reset Password

**Endpoint**: `POST /api/auth/reset-password`

**Description**: Resets user password using verification token from email.

**Request Body**:
```json
{
  "token": "string (required, reset token from email)",
  "new_password": "string (required, minimum 8 characters)"
}
```

**Response (200 OK)**:
```json
{
  "message": "Password reset successfully"
}
```

### Logout

**Endpoint**: `POST /api/auth/logout`

**Description**: Invalidates the current session token.

**Headers**: `Authorization: Bearer <token>`

**Response (200 OK)**:
```json
{
  "message": "Logged out successfully"
}
```

## Document Management

### Upload Document

**Endpoint**: `POST /api/documents/upload`

**Description**: Uploads and processes a document file for AI analysis.

**Headers**: 
- `Authorization: Bearer <token>`
- `Content-Type: multipart/form-data`

**Request Body**: Multipart form data with file attachment

**Supported File Types**: PDF, DOC, DOCX, TXT, XLS, XLSX

**Maximum File Size**: Varies by subscription plan (5MB - 100MB)

**Response (200 OK)**:
```json
{
  "message": "File uploaded and processed successfully",
  "document": {
    "id": 456,
    "filename": "research_paper.pdf",
    "original_filename": "Research Paper on AI.pdf",
    "file_type": ".pdf",
    "file_size": 2048576,
    "upload_date": "2024-01-15T10:30:00Z",
    "processing_status": "completed",
    "chunks_count": 25,
    "entities_extracted": 142
  }
}
```

**Response (413 Payload Too Large)**:
```json
{
  "error": {
    "code": "FILE_TOO_LARGE",
    "message": "File size exceeds plan limit",
    "details": {
      "file_size": 52428800,
      "max_allowed": 26214400,
      "plan": "Pro"
    }
  }
}
```

### List Documents

**Endpoint**: `GET /api/documents/documents`

**Description**: Retrieves list of user's uploaded documents with pagination.

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `page` (optional): Page number (default: 1)
- `per_page` (optional): Items per page (default: 20, max: 100)
- `status` (optional): Filter by processing status (pending, processing, completed, failed)
- `file_type` (optional): Filter by file type (.pdf, .doc, .docx, .txt, .xls, .xlsx)

**Response (200 OK)**:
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
      "chunks_count": 25,
      "entities_extracted": 142
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 45,
    "pages": 3,
    "has_next": true,
    "has_prev": false
  }
}
```

### Get Document Details

**Endpoint**: `GET /api/documents/documents/{document_id}`

**Description**: Retrieves detailed information about a specific document including chunks.

**Headers**: `Authorization: Bearer <token>`

**Path Parameters**:
- `document_id` (required): Document ID

**Query Parameters**:
- `include_chunks` (optional): Include document chunks (default: false)
- `chunk_limit` (optional): Maximum chunks to return (default: 10, max: 100)

**Response (200 OK)**:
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
    "chunks_count": 25,
    "entities_extracted": 142,
    "processing_time": 45.2
  },
  "chunks": [
    {
      "id": 1,
      "chunk_index": 0,
      "content": "Introduction to Artificial Intelligence and Machine Learning...",
      "created_at": "2024-01-15T10:35:00Z",
      "entities_count": 8
    }
  ],
  "statistics": {
    "total_words": 5420,
    "total_sentences": 234,
    "average_chunk_size": 216,
    "entities_by_type": {
      "Person": 15,
      "Organization": 8,
      "Technology": 25,
      "Concept": 94
    }
  }
}
```

### Delete Document

**Endpoint**: `DELETE /api/documents/documents/{document_id}`

**Description**: Deletes a document and all associated data from both databases.

**Headers**: `Authorization: Bearer <token>`

**Path Parameters**:
- `document_id` (required): Document ID

**Response (200 OK)**:
```json
{
  "message": "Document deleted successfully",
  "deleted_items": {
    "document": 1,
    "chunks": 25,
    "entities": 142,
    "relationships": 89
  }
}
```

### Get Document Processing Status

**Endpoint**: `GET /api/documents/documents/{document_id}/status`

**Description**: Retrieves current processing status for a document.

**Headers**: `Authorization: Bearer <token>`

**Path Parameters**:
- `document_id` (required): Document ID

**Response (200 OK)**:
```json
{
  "document_id": 456,
  "status": "processing",
  "progress": 65,
  "stage": "entity_extraction",
  "estimated_completion": "2024-01-15T10:45:00Z",
  "stages": {
    "text_extraction": "completed",
    "chunking": "completed", 
    "entity_extraction": "in_progress",
    "relationship_extraction": "pending",
    "graph_construction": "pending"
  }
}
```

## AI Query Interface

### Query Documents

**Endpoint**: `POST /api/ai/query`

**Description**: Processes natural language questions about uploaded documents using AI.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "question": "string (required, natural language question)",
  "document_ids": ["array of document IDs (optional, queries all if empty)"],
  "max_results": "integer (optional, default: 10, max: 50)",
  "include_sources": "boolean (optional, default: true)",
  "confidence_threshold": "float (optional, 0.0-1.0, default: 0.7)"
}
```

**Response (200 OK)**:
```json
{
  "question": "What are the main findings about machine learning in my documents?",
  "answer": "Based on your documents, the main findings about machine learning include improved accuracy in predictive models through ensemble methods, reduced processing time via optimized algorithms, and enhanced user experience through personalized recommendation systems. The research indicates a 23% improvement in model accuracy and 40% reduction in training time.",
  "confidence": 0.89,
  "query_metadata": {
    "processing_time": 2.34,
    "documents_searched": 3,
    "entities_matched": 15,
    "relationships_traversed": 42
  },
  "sources": [
    {
      "document_id": 456,
      "document_name": "ML Research Paper.pdf",
      "chunk_id": 12,
      "chunk_content": "Our experiments demonstrate a 23% improvement in model accuracy...",
      "relevance_score": 0.92,
      "entity_matches": ["machine learning", "accuracy", "predictive models"]
    }
  ],
  "related_entities": [
    {
      "entity": "machine learning",
      "type": "Technology",
      "confidence": 0.95,
      "occurrences": 8
    }
  ],
  "cypher_query": "MATCH (d:Document)-[:HAS_CHUNK]->(c:Chunk)-[:CONTAINS_ENTITY]->(e:Entity) WHERE e.value CONTAINS 'machine learning' RETURN e, c LIMIT 10"
}
```

**Response (429 Too Many Requests)**:
```json
{
  "error": {
    "code": "QUERY_LIMIT_EXCEEDED",
    "message": "Monthly query limit exceeded",
    "details": {
      "queries_used": 500,
      "queries_limit": 500,
      "reset_date": "2024-02-01T00:00:00Z",
      "plan": "Pro"
    }
  }
}
```

### Search Entities

**Endpoint**: `GET /api/ai/entities/search`

**Description**: Searches for entities across the knowledge graph.

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `q` (required): Search term
- `entity_types` (optional): Comma-separated entity types (Person, Organization, Technology, Concept)
- `document_ids` (optional): Comma-separated document IDs to search within
- `limit` (optional): Maximum results (default: 20, max: 100)
- `min_confidence` (optional): Minimum confidence score (0.0-1.0, default: 0.5)

**Response (200 OK)**:
```json
{
  "search_term": "artificial intelligence",
  "results": [
    {
      "entity": {
        "id": "entity_ai_001",
        "type": "Technology",
        "value": "artificial intelligence",
        "confidence": 0.95,
        "first_mentioned": "chunk_456_0"
      },
      "occurrences": 12,
      "documents": [
        {
          "document_id": 456,
          "document_name": "AI Research.pdf",
          "occurrences": 8
        }
      ],
      "related_entities": [
        {
          "entity": "machine learning",
          "relationship": "RELATES_TO",
          "strength": 0.87
        }
      ]
    }
  ],
  "total_results": 15,
  "query_time": 0.45
}
```

### Get Entity Details

**Endpoint**: `GET /api/ai/entities/{entity_id}`

**Description**: Retrieves detailed information about a specific entity.

**Headers**: `Authorization: Bearer <token>`

**Path Parameters**:
- `entity_id` (required): Entity ID

**Response (200 OK)**:
```json
{
  "entity": {
    "id": "entity_ai_001",
    "type": "Technology",
    "value": "artificial intelligence",
    "confidence": 0.95,
    "first_mentioned": "chunk_456_0",
    "created_at": "2024-01-15T10:35:00Z"
  },
  "statistics": {
    "total_occurrences": 12,
    "documents_count": 3,
    "chunks_count": 8,
    "relationships_count": 15
  },
  "occurrences": [
    {
      "document_id": 456,
      "document_name": "AI Research.pdf",
      "chunk_id": "chunk_456_0",
      "chunk_content": "Artificial intelligence represents a paradigm shift...",
      "context": "Introduction section discussing AI fundamentals"
    }
  ],
  "relationships": [
    {
      "related_entity": {
        "id": "entity_ml_002",
        "value": "machine learning",
        "type": "Technology"
      },
      "relationship_type": "RELATES_TO",
      "strength": 0.87,
      "co_occurrences": 5
    }
  ]
}
```

### Get Document Entities

**Endpoint**: `GET /api/ai/entities/document/{document_id}`

**Description**: Retrieves all entities extracted from a specific document.

**Headers**: `Authorization: Bearer <token>`

**Path Parameters**:
- `document_id` (required): Document ID

**Query Parameters**:
- `entity_types` (optional): Filter by entity types
- `min_confidence` (optional): Minimum confidence score
- `limit` (optional): Maximum results (default: 50, max: 200)

**Response (200 OK)**:
```json
{
  "document_id": 456,
  "document_name": "AI Research.pdf",
  "entities": [
    {
      "id": "entity_123",
      "type": "Person",
      "value": "John Smith",
      "confidence": 0.92,
      "first_occurrence": "chunk_456_2",
      "total_occurrences": 3
    }
  ],
  "statistics": {
    "total_entities": 142,
    "by_type": {
      "Person": 15,
      "Organization": 8,
      "Technology": 25,
      "Concept": 94
    },
    "confidence_distribution": {
      "high": 89,
      "medium": 42,
      "low": 11
    }
  }
}
```

## Subscription Management

### Get Subscription Plans

**Endpoint**: `GET /api/payment/plans`

**Description**: Retrieves all available subscription plans.

**Response (200 OK)**:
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
      "features": {
        "max_documents": 5,
        "max_queries_per_month": 50,
        "max_file_size_mb": 5,
        "ai_models": ["basic"],
        "support_level": "community"
      },
      "stripe_price_id": "price_basic",
      "is_active": true,
      "popular": false
    },
    {
      "id": 2,
      "name": "Pro",
      "description": "Ideal for professionals and small teams",
      "price": 29.99,
      "currency": "USD",
      "billing_interval": "month",
      "features": {
        "max_documents": 50,
        "max_queries_per_month": 500,
        "max_file_size_mb": 25,
        "ai_models": ["basic", "advanced"],
        "support_level": "priority"
      },
      "stripe_price_id": "price_pro",
      "is_active": true,
      "popular": true
    }
  ]
}
```

### Create Subscription

**Endpoint**: `POST /api/payment/create-subscription`

**Description**: Creates a new subscription for the authenticated user.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "plan_id": "integer (required, subscription plan ID)",
  "payment_method_id": "string (required, Stripe payment method ID)",
  "proration_behavior": "string (optional, create_prorations|none, default: create_prorations)"
}
```

**Response (200 OK)**:
```json
{
  "subscription": {
    "id": "sub_1234567890",
    "status": "active",
    "plan": {
      "id": 2,
      "name": "Pro",
      "price": 29.99
    },
    "current_period_start": "2024-01-15T00:00:00Z",
    "current_period_end": "2024-02-15T00:00:00Z",
    "trial_end": null
  },
  "latest_invoice": {
    "id": "in_1234567890",
    "amount_paid": 2999,
    "status": "paid"
  },
  "client_secret": "pi_1234567890_secret_abc123"
}
```

### Get User Subscription

**Endpoint**: `GET /api/payment/subscription`

**Description**: Retrieves current user's subscription details and usage.

**Headers**: `Authorization: Bearer <token>`

**Response (200 OK)**:
```json
{
  "subscription": {
    "id": 1,
    "user_id": 123,
    "plan": {
      "id": 2,
      "name": "Pro",
      "price": 29.99,
      "features": {
        "max_documents": 50,
        "max_queries_per_month": 500,
        "max_file_size_mb": 25
      }
    },
    "status": "active",
    "current_period_start": "2024-01-01T00:00:00Z",
    "current_period_end": "2024-02-01T00:00:00Z",
    "cancel_at_period_end": false,
    "trial_end": null
  },
  "usage": {
    "documents_used": 12,
    "documents_limit": 50,
    "queries_used_this_month": 87,
    "queries_limit": 500,
    "storage_used_mb": 156.7,
    "storage_limit_mb": 1250,
    "usage_reset_date": "2024-02-01T00:00:00Z"
  },
  "billing": {
    "next_billing_date": "2024-02-01T00:00:00Z",
    "amount_due": 29.99,
    "currency": "USD"
  }
}
```

### Update Subscription

**Endpoint**: `PUT /api/payment/subscription`

**Description**: Updates the user's subscription plan.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "plan_id": "integer (required, new subscription plan ID)",
  "proration_behavior": "string (optional, create_prorations|none, default: create_prorations)"
}
```

**Response (200 OK)**:
```json
{
  "message": "Subscription updated successfully",
  "subscription": {
    "id": "sub_1234567890",
    "status": "active",
    "plan": {
      "id": 3,
      "name": "Enterprise",
      "price": 99.99
    },
    "current_period_start": "2024-01-15T00:00:00Z",
    "current_period_end": "2024-02-15T00:00:00Z"
  },
  "proration_amount": 7000
}
```

### Cancel Subscription

**Endpoint**: `POST /api/payment/subscription/cancel`

**Description**: Cancels the user's subscription at the end of the current billing period.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "cancel_immediately": "boolean (optional, default: false)",
  "reason": "string (optional, cancellation reason)"
}
```

**Response (200 OK)**:
```json
{
  "message": "Subscription canceled successfully",
  "subscription": {
    "id": "sub_1234567890",
    "status": "active",
    "cancel_at_period_end": true,
    "canceled_at": "2024-01-15T10:30:00Z",
    "current_period_end": "2024-02-15T00:00:00Z"
  }
}
```

### Reactivate Subscription

**Endpoint**: `POST /api/payment/subscription/reactivate`

**Description**: Reactivates a canceled subscription before the period ends.

**Headers**: `Authorization: Bearer <token>`

**Response (200 OK)**:
```json
{
  "message": "Subscription reactivated successfully",
  "subscription": {
    "id": "sub_1234567890",
    "status": "active",
    "cancel_at_period_end": false,
    "current_period_end": "2024-02-15T00:00:00Z"
  }
}
```

## Payment Methods

### Add Payment Method

**Endpoint**: `POST /api/payment/payment-methods`

**Description**: Adds a new payment method for the user.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "payment_method_id": "string (required, Stripe payment method ID)",
  "set_as_default": "boolean (optional, default: false)"
}
```

**Response (200 OK)**:
```json
{
  "message": "Payment method added successfully",
  "payment_method": {
    "id": "pm_1234567890",
    "type": "card",
    "card": {
      "brand": "visa",
      "last4": "4242",
      "exp_month": 12,
      "exp_year": 2025
    },
    "is_default": true,
    "created_at": "2024-01-15T10:30:00Z"
  }
}
```

### List Payment Methods

**Endpoint**: `GET /api/payment/payment-methods`

**Description**: Retrieves user's saved payment methods.

**Headers**: `Authorization: Bearer <token>`

**Response (200 OK)**:
```json
{
  "payment_methods": [
    {
      "id": "pm_1234567890",
      "type": "card",
      "card": {
        "brand": "visa",
        "last4": "4242",
        "exp_month": 12,
        "exp_year": 2025
      },
      "is_default": true,
      "created_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

### Delete Payment Method

**Endpoint**: `DELETE /api/payment/payment-methods/{payment_method_id}`

**Description**: Removes a payment method from the user's account.

**Headers**: `Authorization: Bearer <token>`

**Path Parameters**:
- `payment_method_id` (required): Payment method ID

**Response (200 OK)**:
```json
{
  "message": "Payment method deleted successfully"
}
```

## User Management

### Get User Profile

**Endpoint**: `GET /api/users/profile`

**Description**: Retrieves the authenticated user's profile information.

**Headers**: `Authorization: Bearer <token>`

**Response (200 OK)**:
```json
{
  "user": {
    "id": 123,
    "username": "john_doe",
    "email": "john@example.com",
    "verified": true,
    "created_at": "2024-01-01T00:00:00Z",
    "last_login": "2024-01-15T10:30:00Z",
    "profile": {
      "first_name": "John",
      "last_name": "Doe",
      "organization": "Acme Corp",
      "timezone": "UTC"
    }
  },
  "statistics": {
    "documents_uploaded": 12,
    "queries_made": 87,
    "total_storage_used_mb": 156.7,
    "account_age_days": 14
  }
}
```

### Update User Profile

**Endpoint**: `PUT /api/users/profile`

**Description**: Updates the authenticated user's profile information.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "first_name": "string (optional)",
  "last_name": "string (optional)",
  "organization": "string (optional)",
  "timezone": "string (optional, valid timezone)"
}
```

**Response (200 OK)**:
```json
{
  "message": "Profile updated successfully",
  "user": {
    "id": 123,
    "username": "john_doe",
    "email": "john@example.com",
    "profile": {
      "first_name": "John",
      "last_name": "Doe",
      "organization": "Acme Corp",
      "timezone": "America/New_York"
    }
  }
}
```

### Change Password

**Endpoint**: `POST /api/users/change-password`

**Description**: Changes the authenticated user's password.

**Headers**: `Authorization: Bearer <token>`

**Request Body**:
```json
{
  "current_password": "string (required)",
  "new_password": "string (required, minimum 8 characters)"
}
```

**Response (200 OK)**:
```json
{
  "message": "Password changed successfully"
}
```

## Error Handling

The API uses standard HTTP status codes and provides detailed error information in a consistent format.

### Error Response Format

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": {
      "field": "specific_field",
      "issue": "detailed issue description"
    },
    "timestamp": "2024-01-15T10:30:00Z",
    "request_id": "req_1234567890"
  }
}
```

### HTTP Status Codes

| Status Code | Description | Common Scenarios |
|-------------|-------------|------------------|
| 200 | OK | Successful request |
| 201 | Created | Resource created successfully |
| 400 | Bad Request | Invalid request parameters, validation errors |
| 401 | Unauthorized | Missing or invalid authentication token |
| 403 | Forbidden | Insufficient permissions, subscription limits |
| 404 | Not Found | Resource not found |
| 409 | Conflict | Resource already exists, conflicting state |
| 413 | Payload Too Large | File size exceeds limits |
| 422 | Unprocessable Entity | Valid request format but semantic errors |
| 429 | Too Many Requests | Rate limit or usage quota exceeded |
| 500 | Internal Server Error | Server-side error |
| 503 | Service Unavailable | Temporary service outage |

### Common Error Codes

| Error Code | Description |
|------------|-------------|
| `VALIDATION_ERROR` | Request validation failed |
| `AUTHENTICATION_FAILED` | Invalid credentials |
| `AUTHORIZATION_FAILED` | Insufficient permissions |
| `RESOURCE_NOT_FOUND` | Requested resource doesn't exist |
| `RESOURCE_CONFLICT` | Resource already exists |
| `FILE_TOO_LARGE` | File exceeds size limits |
| `UNSUPPORTED_FILE_TYPE` | File type not supported |
| `QUERY_LIMIT_EXCEEDED` | Monthly query limit reached |
| `DOCUMENT_LIMIT_EXCEEDED` | Document upload limit reached |
| `PROCESSING_FAILED` | Document processing error |
| `PAYMENT_FAILED` | Payment processing error |
| `SUBSCRIPTION_REQUIRED` | Feature requires active subscription |

## Rate Limiting

The API implements rate limiting to ensure fair usage and system stability.

### Rate Limit Headers

All API responses include rate limit information:

```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640995200
X-RateLimit-Window: 3600
```

### Rate Limit Rules

| Endpoint Category | Limit | Window |
|------------------|-------|---------|
| Authentication | 5 requests | 1 minute |
| Document Upload | 10 requests | 1 hour |
| AI Queries | Plan-based | 1 month |
| General API | 100 requests | 1 hour |
| Search | 50 requests | 1 minute |

### Rate Limit Exceeded Response

```json
{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Too many requests",
    "details": {
      "limit": 100,
      "window": 3600,
      "reset_time": "2024-01-15T11:00:00Z"
    }
  }
}
```

## Webhooks

DocuMind supports webhooks for real-time notifications of important events.

### Webhook Events

| Event | Description |
|-------|-------------|
| `document.processing.completed` | Document processing finished |
| `document.processing.failed` | Document processing failed |
| `subscription.created` | New subscription created |
| `subscription.updated` | Subscription plan changed |
| `subscription.canceled` | Subscription canceled |
| `payment.succeeded` | Payment processed successfully |
| `payment.failed` | Payment processing failed |

### Webhook Payload Example

```json
{
  "event": "document.processing.completed",
  "timestamp": "2024-01-15T10:30:00Z",
  "data": {
    "document_id": 456,
    "user_id": 123,
    "filename": "research_paper.pdf",
    "processing_time": 45.2,
    "entities_extracted": 142,
    "chunks_created": 25
  }
}
```

### Webhook Security

Webhooks are secured using HMAC-SHA256 signatures. Verify the signature using the webhook secret:

```python
import hmac
import hashlib

def verify_webhook(payload, signature, secret):
    expected_signature = hmac.new(
        secret.encode('utf-8'),
        payload,
        hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(signature, expected_signature)
```

This comprehensive API documentation provides all the information needed to integrate with DocuMind's services. For additional support or questions, please contact our development team.

