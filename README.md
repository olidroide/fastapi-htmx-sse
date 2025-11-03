# FastAPI + HTMX + SSE Example

This is a comprehensive example showing how to use FastAPI with HTMX and Server-Sent Events (SSE) to create a real-time web application with minimal JavaScript.

## Features

- FastAPI backend with asynchronous support
- HTMX for dynamic frontend interactions without writing JavaScript
- Server-Sent Events (SSE) for real-time server-to-client communication
- Jinja2 templates for server-side HTML rendering
- Clean, modern UI with minimal custom CSS
- UV for fast Python package management

## Architecture Overview

```mermaid
graph TD
    A[Browser] -->|HTTP Request| B[FastAPI Server]
    B -->|Serve HTML| A
    B -->|SSE Connection| C[SSE Stream]
    C -->|Real-time Events| A
    A -->|HTMX Requests| B
```

## How It Works

The application demonstrates a real-time messaging system using Server-Sent Events (SSE) with HTMX integration:

1. **Initial Page Load**: The browser requests the root endpoint `/` which serves the `index.html` template
2. **User Interaction**: When a user submits a message via the form, HTMX sends a POST request to `/send-message`
3. **SSE Connection**: The server responds with an HTMX SSE connector that establishes a connection to `/sse`
4. **Real-time Updates**: The server sends messages through the SSE stream which HTMX automatically displays

## Requirements

- Python 3.8+
- uv (for package management) or pip

## Dependency Management

This project uses modern Python packaging with `pyproject.toml` as the single source of truth for dependencies. The `uv.lock` file ensures reproducible builds across different environments.

**Files to commit to repository:**

- `pyproject.toml` - Project configuration and dependencies
- `uv.lock` - Locked dependency versions (generated with `uv lock`)

**Note:** The `requirements.txt` file is not needed when using uv with pyproject.toml.

## Installation

### Using UV (Recommended)

1. Install dependencies using uv directly from pyproject.toml:

   ```bash
   uv pip install -e .
   ```

   To include development dependencies:

   ```bash
   uv pip install -e .[dev]
   ```

### Using Pip

1. Create a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -e .
   ```

   Or install directly with pip:

   ```bash
   pip install fastapi uvicorn jinja2 python-multipart
   ```

## Running the Application

### Method 1: Using the start script (Recommended)

```bash
./start.sh
```

### Method 2: Manual start

1. Start the server:

   ```bash
   uvicorn app.main:app --reload
   ```

   Or if using pip:

   ```bash
   python -m uvicorn app.main:app --reload
   ```

2. Open your browser to <http://localhost:8000>

## Application Structure

```mermaid
graph LR
    A[app/main.py] -->|Routes| B[FastAPI App]
    A -->|Templates| C[app/templates/index.html]
    A -->|Static Files| D[app/static]
    C -->|HTMX| E[Client Interactions]
    B -->|SSE| F[Real-time Events]
```

### Backend (FastAPI)

The backend is built with FastAPI and consists of:

- **`app/main.py`**: Main application file with all routes and SSE implementation
- **Endpoints**:
  - `GET /`: Serves the main HTML page
  - `POST /send-message`: Handles form submissions and initializes SSE connection
  - `GET /sse`: Provides the Server-Sent Events stream

### Frontend (HTMX + SSE)

The frontend uses HTMX to handle interactions without custom JavaScript:

- **`app/templates/index.html`**: Main template with HTMX attributes
- **HTMX SSE Extension**: Handles the SSE connection and message processing
- **Custom Event Handling**: JavaScript event listeners for SSE lifecycle events

## SSE Implementation Details

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Client->>Server: GET /
    Server->>Client: index.html
    
    Client->>Server: POST /send-message
    Server->>Client: SSE connector HTML
    
    Client->>Server: SSE Connection
    Server->>Client: SSE Stream Established
    
    loop Every 1 second
        Server->>Client: Server message
    end
    
    Server->>Client: Close event
```

The SSE implementation includes:

1. **SSEMessage Model**: A Pydantic model that formats messages according to the SSE specification
2. **Event Generator**: An async generator that yields SSE messages at regular intervals
3. **SSE Endpoint**: A FastAPI endpoint that returns a StreamingResponse with the proper headers
4. **Event Types**: Support for different event types (message, close, error)

## HTMX Integration

HTMX is used to:

1. Handle form submissions without page refresh
2. Establish SSE connections through the `hx-ext="sse"` extension
3. Process incoming SSE messages and update the DOM
4. Manage connection lifecycle events

## Custom JavaScript

Minimal custom JavaScript is used only for:

1. Handling SSE lifecycle events (open, close, error)
2. Processing incoming messages before HTMX renders them
3. Updating connection status display
4. Preventing default behavior for certain SSE events

## Contributing

Feel free to fork this repository and submit pull requests with improvements or bug fixes.

## License

This project is open source and available under the MIT License.
