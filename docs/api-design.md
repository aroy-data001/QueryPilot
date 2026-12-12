# QueryPilot — API Design

## 1. Overview

QueryPilot uses REST APIs for communication between the React frontend and FastAPI backend.

All API endpoints will use JSON for request and response bodies unless otherwise specified.

### Base URL

Development:

http://localhost:8000/api/v1

## 2. API Endpoints

### 2.1 Health Check

**Endpoint:** GET /health

**Purpose:**

Check whether the backend application is running.

**Example Response:**

```json
{
  "status": "healthy"
}
```

**Possible Status Codes:**
- 200: Application is running.

### 2.2 Database Connection Status

**Endpoint:** GET /database/status

**Purpose:**

Check whether the predefined sample PostgreSQL database is reachable.

**Example Response:**

```json
{
  "connected": true,
  "database": "northwind",
  "database_type": "postgresql"
}
```

**Possible Status Codes:**
- 200: Status retrieved successfully.
- 503: Database unavailable.

### 2.3 Database Schema

**Endpoint:** GET /database/schema

**Purpose:**

Retrieve database schema information, including tables, columns and relationships.

**Example Response:**

```json
{
  "tables": [
    {
      "name": "customers",
      "columns": [
        {
          "name": "customer_id",
          "type": "character varying",
          "nullable": false
        },
        {
          "name": "company_name",
          "type": "character varying",
          "nullable": false
        }
      ],
      "primary_keys": [
        "customer_id"
      ],
      "foreign_keys": []
    }
  ]
}
```

**Possible Status Codes:**
- 200: Schema retrieved successfully.
- 503: Database unavailable.
- 500: Internal server error.

### 2.4 Natural Language Query

**Endpoint:** POST /queries

**Purpose:**

Process a natural-language question through the complete QueryPilot pipeline.

This is the primary application endpoint.

**Request Body:**

```json
{
  "question": "Show the top 5 customers by total order value"
}
```

**Request Validation:**

- Question must not be empty.
- Question must be a string.
- Maximum question length should be defined by backend validation.

**Example Response:**

```json
{
  "query_id": "example-id",
  "question": "Show the top 5 customers by total order value",
  "generated_sql": "SELECT ...",
  "validation": {
    "is_valid": true,
    "message": "SQL validation successful"
  },
  "columns": [
    "customer_id",
    "total_order_value"
  ],
  "rows": [
    {
      "customer_id": "ALFKI",
      "total_order_value": 15000
    }
  ],
  "row_count": 1,
  "execution_time_ms": 42,
  "explanation": "Customer ALFKI has the highest total order value.",
  "visualization": {
    "type": "bar",
    "x_key": "customer_id",
    "y_key": "total_order_value"
  }
}
```

The values above are illustrative.

**Possible Status Codes:**

- 200: Query processed successfully.
- 400: Invalid request.
- 422: SQL validation failed.
- 502: LLM provider failure.
- 503: Database unavailable.
- 504: Query execution timeout.
- 500: Unexpected internal error.

## 3. Standard Error Response

All API errors should follow a consistent structure.

**Example:**

```json
{
  "error": {
    "code": "SQL_VALIDATION_FAILED",
    "message": "The generated SQL contains a prohibited operation."
  }
}
```

### Expected Error Codes

| Error Code | Description |
|---|---|
| INVALID_REQUEST | Invalid request data |
| DATABASE_UNAVAILABLE | PostgreSQL connection failure |
| LLM_GENERATION_FAILED | Groq API failure |
| SQL_VALIDATION_FAILED | Generated SQL rejected |
| QUERY_EXECUTION_FAILED | Database execution failure |
| QUERY_TIMEOUT | Query exceeded execution limit |
| INTERNAL_SERVER_ERROR | Unexpected backend failure |

Internal stack traces and sensitive information must never be returned to the frontend.

## 4. API Versioning

All application endpoints will use the `/api/v1` prefix.

Future breaking API changes can be introduced under a new version.

## 5. Communication Rules

- Frontend communicates with the backend through HTTP.
- Request and response bodies use JSON.
- Backend handles database and LLM communication.
- Frontend never communicates directly with PostgreSQL.
- API keys and database credentials remain on the backend.
- All responses should follow consistent naming and data structures.

## 6. Future API Extensions

The following endpoints may be added in later versions:

- GET /queries/history
- GET /queries/{query_id}
- POST /queries/{query_id}/follow-up
- POST /queries/{query_id}/optimize
- GET /saved-queries
- POST /saved-queries

These are not part of the initial MVP API implementation.