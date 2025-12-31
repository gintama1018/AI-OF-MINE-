# JARVIS Plugin Development Guide

## Introduction

JARVIS plugins extend the capabilities of the AI assistant by adding new skills and integrations. Plugins are sandboxed, versioned, and managed through a secure lifecycle.

## Quick Start

### Create a New Plugin

```bash
# Using the CLI
npx jarvis-cli init my-awesome-plugin

# Follow the prompts
? Plugin description: My awesome plugin for JARVIS
? Author name: Your Name
? Runtime: python
? Required permissions: files.read, network.access
```

This will create:
```
plugins/community/my-awesome-plugin/
├── manifest.json           # Plugin metadata and configuration
├── main.py                 # Main plugin code (Python)
├── requirements.txt        # Python dependencies
├── tests/
│   └── test_plugin.py     # Unit tests
└── README.md              # Documentation
```

## Plugin Manifest

The `manifest.json` file defines your plugin's metadata, capabilities, and permissions.

### Complete Example

```json
{
  "name": "my-awesome-plugin",
  "version": "1.0.0",
  "description": "An awesome plugin that does amazing things",
  "author": "Your Name",
  "homepage": "https://github.com/you/my-awesome-plugin",
  "repository": "https://github.com/you/my-awesome-plugin",
  
  "capabilities": [
    {
      "name": "do_something_cool",
      "description": "Does something really cool",
      "input_schema": {
        "type": "object",
        "properties": {
          "param1": {
            "type": "string",
            "description": "First parameter"
          },
          "param2": {
            "type": "number",
            "description": "Second parameter",
            "default": 42
          }
        },
        "required": ["param1"]
      },
      "output_schema": {
        "type": "object",
        "properties": {
          "result": {
            "type": "string",
            "description": "The result"
          },
          "status": {
            "type": "string",
            "enum": ["success", "error"]
          }
        }
      },
      "requires_confirmation": false,
      "scopes": ["network.access"],
      "timeout": 30000
    }
  ],
  
  "permissions": {
    "scopes": ["network.access", "files.read"],
    "sensitive_data": ["api_keys"],
    "network_access": true,
    "network": {
      "allowed_domains": ["api.example.com", "*.github.com"],
      "protocols": ["https"],
      "max_requests_per_minute": 60
    },
    "filesystem": {
      "allowed_paths": ["/user/documents"],
      "operations": ["read"]
    }
  },
  
  "lifecycle": {
    "startup": "python main.py",
    "health_check": "/health",
    "shutdown": "SIGTERM",
    "restart_on_failure": true
  },
  
  "runtime": "python",
  "runtime_version": ">=3.11",
  "dependencies": {
    "fastapi": ">=0.104.0",
    "requests": ">=2.31.0"
  },
  
  "icon": "icon.png",
  "category": "productivity",
  "tags": ["automation", "files", "productivity"]
}
```

### Manifest Fields

| Field | Required | Description |
|-------|----------|-------------|
| `name` | Yes | Unique plugin name (alphanumeric + `-_`) |
| `version` | Yes | Semantic version (e.g., `1.0.0`) |
| `description` | Yes | Brief description of plugin |
| `author` | Yes | Author name or organization |
| `capabilities` | Yes | Array of capabilities (see below) |
| `permissions` | Yes | Required permissions |
| `lifecycle` | Yes | Lifecycle configuration |
| `runtime` | No | Runtime environment (`python`, `node`, `go`) |
| `homepage` | No | Plugin homepage URL |
| `repository` | No | Source code repository URL |

## Capabilities

Capabilities are the actions your plugin can perform. Each capability is exposed as an API endpoint.

### Capability Structure

```json
{
  "name": "capability_name",
  "description": "What this capability does",
  "input_schema": { /* JSON Schema */ },
  "output_schema": { /* JSON Schema */ },
  "requires_confirmation": false,
  "scopes": ["required.scope"],
  "timeout": 30000
}
```

### Example: File Search Capability

```json
{
  "name": "search_files",
  "description": "Search for files by name, type, or content",
  "input_schema": {
    "type": "object",
    "properties": {
      "query": {
        "type": "string",
        "description": "Search query"
      },
      "file_type": {
        "type": "string",
        "description": "File extension filter",
        "pattern": "^\\.[a-z0-9]+$"
      },
      "max_results": {
        "type": "integer",
        "default": 10,
        "minimum": 1,
        "maximum": 100
      }
    },
    "required": ["query"]
  },
  "output_schema": {
    "type": "object",
    "properties": {
      "files": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "path": { "type": "string" },
            "name": { "type": "string" },
            "size": { "type": "integer" },
            "modified": { "type": "string", "format": "date-time" }
          }
        }
      },
      "total": { "type": "integer" }
    }
  },
  "requires_confirmation": false,
  "scopes": ["files.read"],
  "timeout": 5000
}
```

## Permission System

### Available Scopes

| Scope | Description |
|-------|-------------|
| `files.read` | Read files |
| `files.write` | Create/modify files |
| `files.delete` | Delete files |
| `calendar.read` | Read calendar events |
| `calendar.write` | Create/modify events |
| `email.read` | Read emails |
| `email.send` | Send emails |
| `system.info` | Read system information |
| `system.control` | Control system (volume, etc.) |
| `network.access` | Network access |
| `app.launch` | Launch applications |
| `clipboard.read` | Read clipboard |
| `clipboard.write` | Write to clipboard |

### Requires Confirmation

For sensitive actions, set `requires_confirmation: true`. JARVIS will ask the user before executing.

```json
{
  "name": "delete_file",
  "requires_confirmation": true,
  "scopes": ["files.delete"]
}
```

## Plugin Implementation

### Python Plugin

```python
"""
My Awesome Plugin for JARVIS
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()


# Input/Output models
class SearchInput(BaseModel):
    query: str
    file_type: Optional[str] = None
    max_results: int = 10


class FileResult(BaseModel):
    path: str
    name: str
    size: int
    modified: str


class SearchOutput(BaseModel):
    files: List[FileResult]
    total: int


# Capability implementation
@app.post("/execute/search_files", response_model=SearchOutput)
async def search_files(data: SearchInput):
    """
    Search for files matching the query
    """
    logger.info(f"Searching files: query={data.query}")
    
    try:
        # Your implementation here
        files = []  # ... search logic ...
        
        return SearchOutput(
            files=files,
            total=len(files)
        )
    except Exception as e:
        logger.error(f"Error searching files: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Health check endpoint (required)
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "plugin": "my-awesome-plugin",
        "version": "1.0.0"
    }


# Startup event
@app.on_event("startup")
async def startup():
    logger.info("Plugin starting up...")
    # Initialize resources


# Shutdown event
@app.on_event("shutdown")
async def shutdown():
    logger.info("Plugin shutting down...")
    # Cleanup resources


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
```

### Node.js Plugin

```javascript
const express = require('express');
const app = express();

app.use(express.json());

// Capability endpoint
app.post('/execute/search_files', async (req, res) => {
  const { query, file_type, max_results } = req.body;
  
  try {
    // Your implementation here
    const files = []; // ... search logic ...
    
    res.json({
      files,
      total: files.length
    });
  } catch (error) {
    console.error('Error:', error);
    res.status(500).json({ error: error.message });
  }
});

// Health check (required)
app.get('/health', (req, res) => {
  res.json({
    status: 'healthy',
    plugin: 'my-awesome-plugin',
    version: '1.0.0'
  });
});

const PORT = process.env.PORT || 8080;
app.listen(PORT, () => {
  console.log(`Plugin running on port ${PORT}`);
});
```

## Testing

### Unit Tests (Python)

```python
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_search_files_success():
    response = client.post(
        "/execute/search_files",
        json={
            "query": "test.txt",
            "max_results": 10
        }
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "files" in data
    assert "total" in data


def test_search_files_validation():
    # Missing required field
    response = client.post(
        "/execute/search_files",
        json={"max_results": 10}
    )
    
    assert response.status_code == 422  # Validation error


def test_health_check():
    response = client.get("/health")
    
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
```

### Run Tests

```bash
# Python
pytest

# Node.js
npm test
```

## Validation & Deployment

### Validate Manifest

```bash
npx jarvis-cli plugin:validate manifest.json
```

### Build Plugin

```bash
# Build Docker image
docker build -t my-awesome-plugin .

# Test locally
docker run -p 8080:8080 my-awesome-plugin
```

### Deploy Plugin

```bash
# Deploy to JARVIS
npx jarvis-cli deploy

# Or manually register
curl -X POST http://localhost:8000/plugins/register \
  -H "Content-Type: application/json" \
  -d @manifest.json
```

## Best Practices

### 1. Error Handling

```python
try:
    result = some_operation()
except ValueError as e:
    # Return user-friendly errors
    raise HTTPException(
        status_code=400,
        detail=f"Invalid input: {e}"
    )
except Exception as e:
    # Log internal errors
    logger.error(f"Internal error: {e}")
    raise HTTPException(
        status_code=500,
        detail="Internal server error"
    )
```

### 2. Logging

```python
# Use structured logging
logger.info("Operation started", extra={
    "user_id": user_id,
    "action": "search_files",
    "query": query
})
```

### 3. Input Validation

```python
class SearchInput(BaseModel):
    query: str
    
    @validator('query')
    def validate_query(cls, v):
        if len(v) < 2:
            raise ValueError("Query too short")
        return v.strip()
```

### 4. Async/Await

```python
# Use async for I/O operations
@app.post("/execute/fetch_data")
async def fetch_data(url: str):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            return await response.json()
```

### 5. Resource Cleanup

```python
@app.on_event("shutdown")
async def shutdown():
    # Close connections
    await db.disconnect()
    await cache.close()
```

## Common Patterns

### API Integration

```python
import aiohttp

@app.post("/execute/fetch_weather")
async def fetch_weather(city: str):
    api_key = os.getenv("WEATHER_API_KEY")
    url = f"https://api.weather.com/v1/weather?city={city}&key={api_key}"
    
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()
            return {"temperature": data["temp"], "conditions": data["conditions"]}
```

### Database Access

```python
from sqlalchemy.ext.asyncio import AsyncSession

@app.post("/execute/save_note")
async def save_note(title: str, content: str, db: AsyncSession):
    note = Note(title=title, content=content)
    db.add(note)
    await db.commit()
    return {"id": note.id, "status": "saved"}
```

## Troubleshooting

### Plugin Not Loading

1. Check manifest validation: `jarvis-cli plugin:validate manifest.json`
2. Check logs: `jarvis logs plugin-name`
3. Verify all required fields are present
4. Ensure runtime dependencies are installed

### Permission Denied

1. Check `scopes` in manifest match capability requirements
2. Verify user has granted necessary permissions
3. Check plugin sandbox restrictions

### Health Check Failing

1. Ensure `/health` endpoint returns 200 OK
2. Check plugin process is running
3. Verify port binding
4. Check container logs

## Resources

- [Plugin Examples](../examples/plugins/)
- [API Reference](../api/plugins.md)
- [Security Guidelines](../architecture/security.md)
- [Community Plugins](https://github.com/jarvis-ai/community-plugins)

## Support

- Discord: [Join our community](https://discord.gg/jarvis)
- Issues: [GitHub Issues](https://github.com/your-org/jarvis/issues)
- Email: plugins@jarvis-ai.dev
