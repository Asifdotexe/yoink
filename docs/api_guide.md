# Yoink API guide

The `yoink-api` service provides HTTP endpoints to sanitize code snippets or pack entire codebases remotely.

## Running the API server

Start the server with uvicorn:

```bash
# Starts the server on http://localhost:8000
python -m uvicorn yoink.api.main:app --reload
```

Interactive OpenAPI docs are available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## Endpoints

### 1. Sanitize content
`POST /api/v1/sanitize`

Strips comments and excess whitespace, masks secrets, and applies compliance patterns to a single code snippet.

**Request body:**
```json
{
  "content": "def run():\n    # This is a secret key\n    api_key = \"AKIA1234567890ABCDEF\"\n    # Connect to local database\n    db_url = \"http://db.internal.net\"\n    return True",
  "file_extension": ".py",
  "strip_comments": true,
  "strip_whitespace": true,
  "mask_secrets": true,
  "custom_secrets": null,
  "compliance_patterns": {
    "\\b[a-zA-Z0-9.-]+\\.internal\\.net\\b": "[PROPRIETARY_ENDPOINT]"
  }
}
```

**Response:**
```json
{
  "sanitized_content": "def run():\n    api_key = <AWS_ACCESS_KEY>\n    db_url = \"http://[PROPRIETARY_ENDPOINT]\"\n    return True"
}
```

---

### 2. Pack files
`POST /api/v1/pack`

Takes multiple file paths and contents and assembles them into a packed Markdown document.

**Request body:**
```json
{
  "files": [
    {
      "path": "main.py",
      "content": "import helper\n# Comment\nhelper.greet()"
    },
    {
      "path": "helper.py",
      "content": "def greet():\n    print('Hello')"
    }
  ],
  "strip_comments": true,
  "strip_whitespace": true,
  "mask_secrets": true,
  "custom_secrets": null,
  "compliance_patterns": {
    "\\bYoinkCorp\\b": "[COMPANY_NAME]"
  },
  "visualize": true
}
```

**Response:**
```json
{
  "total_files": 2,
  "packed_content": "# Yoink Codebase Pack\n..."
}
```

---

### 3. Pack ZIP
`POST /api/v1/pack-zip` (`multipart/form-data`)

Accepts a ZIP archive of a project and returns packed Markdown. If `.yoinkconfig.json` is in the ZIP root, the server reads it automatically and applies your scanner excludes, secret masking, and compliance patterns.

**Parameters:**
- `zip_file`: File (binary ZIP)
- `strip_comments`: bool (default: `true`)
- `strip_whitespace`: bool (default: `true`)
- `mask_secrets`: bool (default: `true`)
- `visualize`: bool (default: `true`)

---

## Deployment to Render

The repository includes a [render.yaml](../render.yaml) Blueprint file for automated deployment.

### Manual setup
If deploying manually through the Render Dashboard:
1. Create a new **Web Service** and connect your repository.
2. Set the **Environment / Runtime** to `Python`.
3. Set the **Build Command** to:
   ```bash
   pip install --upgrade pip && pip install .
   ```
4. Set the **Start Command** to:
   ```bash
   uvicorn yoink.api.main:app --host 0.0.0.0 --port $PORT
   ```
5. (Optional) Add `PYTHON_VERSION` with value `3.10.12`.
