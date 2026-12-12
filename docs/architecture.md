# QueryPilot — System Architecture

## 1. Overview

QueryPilot follows a modular monolithic architecture.

The backend will be developed using Python and FastAPI. Different responsibilities, such as database connectivity, schema discovery, AI integration, SQL validation and query execution, will be separated into independent modules.

The frontend will be developed using React and Tailwind CSS.

The application will communicate with the Groq API for LLM inference and PostgreSQL for database operations.

## 2. Architecture Design Principles

The architecture follows these principles:

- Separation of concerns: Each module has a clearly defined responsibility.
- Modularity: Components should be independently understandable and maintainable.
- Reusability: Common functionality should be reusable across the application.
- Security: The backend must control database access and SQL execution.
- Simplicity: Avoid unnecessary frameworks and architectural abstractions.

## 3. Major System Components

### 3.1 Frontend Layer

Technology: React and Tailwind CSS.

Responsibilities:
- Provide an interface for natural-language questions.
- Display generated SQL queries.
- Display query execution results.
- Display natural-language explanations.
- Render charts and other visualizations.
- Display application and database status.

The frontend communicates with the backend through REST APIs.

### 3.2 API Layer

Technology: FastAPI.

Responsibilities:
- Receive HTTP requests from the frontend.
- Validate incoming request data.
- Invoke appropriate backend services.
- Return structured JSON responses.
- Handle API-level errors.

API routes must not contain complex business logic.

### 3.3 Query Orchestration Layer

Responsibilities:

- Coordinate the complete query-processing workflow.
- Retrieve relevant database schema information.
- Request SQL generation from the AI service.
- Pass generated SQL to the validation service.
- Execute validated queries.
- Process results and request explanations.
- Construct the final response.

The orchestration layer connects the individual backend services.

### 3.4 Database Layer

Technology: PostgreSQL and SQLAlchemy.

Responsibilities:
- Establish database connections.
- Manage database sessions.
- Retrieve database metadata.
- Discover tables, columns and relationships.
- Execute validated SQL queries.
- Return structured query results.

A predefined sample PostgreSQL database will be used initially.

### 3.5 Schema Discovery Service

Responsibilities:

- Inspect PostgreSQL metadata.
- Retrieve table and column information.
- Identify primary and foreign keys.
- Build a structured representation of the database schema.
- Provide relevant schema information to the AI service.

Schema metadata may be cached to reduce repeated database inspection.

### 3.6 AI Service

Technology: Groq API.

Responsibilities:
- Communicate with the LLM.
- Construct prompts using user questions and schema information.
- Generate SQL queries.
- Generate natural-language explanations of query results.

The AI service must not directly execute SQL against the database.

### 3.7 SQL Validation Service

Technology: SQLGlot.

Responsibilities:
- Parse generated SQL.
- Verify that only permitted SQL statements are present.
- Reject multiple statements.
- Check permitted tables and schemas.
- Enforce application-level SQL restrictions.

Only validated SQL can proceed to the execution layer.

### 3.8 Query Execution Service

Responsibilities:
- Execute validated SQL against PostgreSQL.
- Use a read-only database connection.
- Enforce execution timeouts.
- Apply result-size restrictions.
- Handle database execution errors.

### 3.9 Result Processing Service

Responsibilities:
- Convert database results into structured data.
- Extract column information.
- Calculate execution metadata.
- Prepare data for frontend consumption.
- Determine suitable basic visualization configurations.

### 3.10 Explanation Service

Responsibilities:
- Receive processed query results.
- Construct explanation prompts.
- Request natural-language explanations from Groq.
- Return explanations to the orchestration layer.

## 4. Query Processing Workflow

The application follows this sequence:

1. The user submits a natural-language question through React.
2. FastAPI receives the request.
3. The query orchestrator retrieves relevant schema information.
4. The AI service sends the question and schema context to Groq.
5. Groq generates an SQL query.
6. The SQL validation service parses and validates the generated SQL.
7. Invalid queries are rejected.
8. Validated queries are passed to the query execution service.
9. PostgreSQL executes the query using a read-only connection.
10. Query results are processed.
11. The explanation service generates a natural-language summary.
12. The backend constructs a structured JSON response.
13. React displays the SQL, results, explanation and visualization.

## 5. Database Architecture

QueryPilot has two logical database responsibilities.

### Analytical Database

Database: Northwind PostgreSQL.

Purpose:
- Store sample business data.
- Provide data for analytical queries.
- Serve as the target database for SQL generation and execution.

### Application Database

Database: QueryPilot PostgreSQL.

Purpose:
- Store application-related information when persistence features are introduced.
- Support future query history and saved queries.
- Store future application metadata.

For the initial MVP, persistent query history is not required.

The two database responsibilities must remain logically separated.

## 6. Proposed Backend Directory Structure

backend/
    app/
        api/
            routes/
            dependencies.py

        core/
            config.py
            logging.py

        db/
            connection.py
            session.py
            schema_inspector.py

        services/
            ai_service.py
            sql_generator.py
            sql_validator.py
            query_executor.py
            result_explainer.py

        models/
        schemas/
        main.py

    tests/
    pyproject.toml
    Dockerfile

The exact structure may be adjusted during implementation as responsibilities become clearer.

## 7. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React |
| Styling | Tailwind CSS |
| Backend | FastAPI |
| Programming Language | Python |
| Database | PostgreSQL |
| Database Toolkit | SQLAlchemy |
| LLM Provider | Groq API |
| SQL Parsing | SQLGlot |
| Visualization | Recharts |
| Testing | pytest |
| Containerization | Docker |

## 8. Future Architectural Extensions

The architecture should allow future integration of:

- Multiple database engines.
- User authentication.
- Query history and saved queries.
- Conversational follow-up questions.
- Query optimization.
- Advanced analytical insights.
- Export functionality.

These extensions are outside the initial MVP scope.