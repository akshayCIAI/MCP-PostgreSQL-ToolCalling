# PostgreSQL FastMCP Server

A FastMCP server that provides tools for PostgreSQL database introspection with support for listing tables, describing table schemas, and reading the complete database schema.

## Setup

### Prerequisites
- Python 3.10+
- PostgreSQL server running on 3.111.168.228
- PostgreSQL credentials: user `postgres`, password `post2@26`

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

### Configuration

The server uses the following connection parameters (configured in `postgres_server.py`):
- **Host**: 3.111.168.228
- **User**: postgres
- **Password**: post2@26
- **Port**: 5432
- **Database**: postgres

To modify these, edit the `DB_CONFIG` dictionary in `postgres_server.py`.

## Usage

### Running the Server

```bash
python postgres_server.py
```

The server will start and listen for MCP protocol requests via stdio.

### Testing with the Client

Run the test client to verify all tools are working:

```bash
python test_client.py
```

This will:
1. Start the PostgreSQL MCP server
2. Connect to it as a client
3. Test all available tools
4. Display results
5. Shutdown the server

## Available Tools

### 1. list_tables
Lists all tables in the public schema of the database.

**Parameters**: None

**Response**:
```json
{
  "success": true,
  "tables": ["table1", "table2", ...],
  "count": 5
}
```

### 2. describe_table
Describes the structure of a specific table, including column names, data types, nullability, and defaults.

**Parameters**:
- `table_name` (string, required): The name of the table to describe

**Response**:
```json
{
  "success": true,
  "table_name": "my_table",
  "columns": [
    {
      "column_name": "id",
      "data_type": "integer",
      "is_nullable": "NO",
      "column_default": "nextval('my_table_id_seq'::regclass)"
    },
    ...
  ]
}
```

### 3. read_schema
Reads the complete schema of the database including all tables and their columns.

**Parameters**: None

**Response**:
```json
{
  "success": true,
  "schema": {
    "table1": [
      {
        "column_name": "id",
        "data_type": "integer",
        "is_nullable": "NO"
      },
      ...
    ],
    "table2": [...]
  }
}
```

## Error Handling

The server returns JSON responses with `success` and `error` fields for any failures:

```json
{
  "success": false,
  "error": "Table 'nonexistent_table' not found"
}
```

## Architecture

- **postgres_server.py**: FastMCP server implementation with PostgreSQL tools
- **test_client.py**: Test client that demonstrates all tool usage
- **requirements.txt**: Python package dependencies

## Notes

- Only tables in the `public` schema are queried by default
- All responses are formatted as JSON for easy parsing
- The server handles connection errors gracefully
- All database connections are properly closed after use
