# QueryPilot — Project Requirements

## 1. Project Overview

QueryPilot is an AI-powered data analyst application that allows users to interact with relational databases using natural language.

Instead of manually writing SQL queries, users can ask questions in plain English. QueryPilot uses an LLM to understand the question, generate SQL, validate it, execute it against a PostgreSQL database, and present the results in an understandable format.

The application will also provide natural-language explanations and visual representations of query results.

## 2. Project Objectives

The primary objectives of QueryPilot are:

- Enable users to query databases without manually writing SQL.
- Automatically understand database schemas.
- Generate SQL queries using an LLM.
- Validate generated SQL before execution.
- Execute queries safely against PostgreSQL.
- Explain query results using natural language.
- Visualize analytical results through charts.

## 3. Functional Requirements

Functional requirements describe what the application must do.

### FR-01: Database Connectivity
The application must connect to a predefined sample PostgreSQL database.

### FR-02: Schema Discovery
The application must retrieve database metadata, including:
- Table names.
- Column names.
- Data types.
- Primary keys.
- Foreign-key relationships.

### FR-03: Natural Language Input
Users must be able to submit analytical questions using plain English.

### FR-04: SQL Generation
The application must use the Groq API to convert natural-language questions into SQL queries using relevant database schema information.

### FR-05: SQL Validation
Generated SQL must be parsed and validated before execution.

The application must reject prohibited SQL statements and unauthorized database access.

### FR-06: Safe Query Execution
The application must execute validated SQL queries using a read-only PostgreSQL database role.

Query execution must have appropriate time and result-size limits.

### FR-07: Result Processing
The application must retrieve and structure database query results into a format suitable for frontend consumption.

### FR-08: Result Explanation
The application must generate natural-language explanations of query results using the Groq API.

### FR-09: Data Visualization
The application must provide appropriate visualizations for query results, including charts such as bar charts and line charts where applicable.

### FR-10: Error Handling
The application must handle database errors, invalid SQL, LLM failures and query timeouts without exposing sensitive internal information.

## 4. Non-Functional Requirements

Non-functional requirements describe how the application should operate.

### NFR-01: Security
- Database credentials must not be exposed to the frontend.
- Database access must use a read-only role.
- Generated SQL must never be trusted without validation.
- API keys must be stored securely using environment variables.

### NFR-02: Performance
- Database queries must have execution time limits.
- Query results must have a maximum row limit.
- Schema metadata should be cached where appropriate.

### NFR-03: Reliability
The application must handle failures gracefully and return consistent error responses.

### NFR-04: Maintainability
The backend must follow a modular architecture with clear separation of responsibilities.

### NFR-05: Scalability
The architecture should allow future expansion to multiple databases, additional users and advanced analytical capabilities.

### NFR-06: Usability
The frontend must provide a simple interface for submitting questions, viewing SQL, inspecting results and understanding explanations.

## 5. MVP Scope

The initial version of QueryPilot will include:

- One predefined PostgreSQL sample database.
- Automatic database schema discovery.
- Natural-language question input.
- AI-powered SQL generation through Groq.
- SQL parsing and validation.
- Read-only SQL execution.
- Structured query results.
- AI-generated result explanations.
- Basic data visualization.
- Error handling.

The application will initially operate as a single-user system without authentication.

## 6. Features Excluded from MVP

The following features are planned for future versions:

- Multiple database connections.
- User authentication and authorization.
- Query history and saved queries.
- Conversational follow-up questions.
- Automatic query optimization.
- Advanced analytical insights.
- CSV and Excel exports.
- Support for database engines other than PostgreSQL.

## 7. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Database Toolkit | SQLAlchemy |
| LLM Provider | Groq API |
| SQL Parser | SQLGlot |
| Frontend | React |
| Styling | Tailwind CSS |
| Charts | Recharts |
| Containerization | Docker |

The technology stack may evolve as development progresses.

## 8. Project Success Criteria

The MVP will be considered successful when:

1. The application can connect to the sample PostgreSQL database.
2. It can retrieve and understand the database schema.
3. It can generate relevant SQL from natural-language questions.
4. It can reject invalid or prohibited SQL.
5. It can execute valid read-only queries.
6. It can explain query results in natural language.
7. It can visualize query results through appropriate charts.
8. The complete workflow operates through the React frontend.