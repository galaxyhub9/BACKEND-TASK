This document outlines the architectural decisions made to ensure the application can handle growth in users and data volume.

1. Stateless Authentication (JWT)
 - The system uses JSON Web Tokens (JWT) for session management.

 - Authentication data is stored in the token itself rather than on the server's memory.

 - Impact: This allows the backend to be horizontally scaled across multiple servers without requiring shared session storage.

2. Asynchronous Architecture
 - The backend is built using FastAPI’s async/await framework.

 - This design allows the server to handle many concurrent requests without waiting for one to finish before starting another.

 - Impact: High efficiency in handling simultaneous user connections.

3. Database Indexing
 - A database Index is applied to the owner_id column in the tasks table.

 - This allows the database to locate a user's tasks directly instead of searching every row in the table.

 - Impact: Data retrieval remains fast even as the number of tasks grows into the millions.

4. API Versioning
 - All endpoints are prefixed with /api/v1/.

 - Impact: This structure allows for future updates (v2) to be deployed without breaking the current version of the application for existing users.