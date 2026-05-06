# Quick Start Guide

## Initial Setup

### Step 1: Test Connection
First, verify you can connect to PostgreSQL:

```bash
python setup_test.py
```

This will:
- Test the connection to your PostgreSQL server
- Show the PostgreSQL version
- List tables in your database
- Confirm everything is ready

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Server
In **Terminal 1**, start the MCP server:
```bash
python postgres_server.py
```

You should see it waiting for connections.

### Step 4: Run the Test Client
In **Terminal 2**, run the test client:
```bash
python test_client.py
```

This will test all three tools:
1. **list_tables** - Shows all tables in your database
2. **describe_table** - Shows structure of a specific table
3. **read_schema** - Shows complete database schema

## File Structure

```
mcp-pg/
├── postgres_server.py      # Main FastMCP server
├── test_client.py          # Test client for the server
├── setup_test.py           # Connection test utility
├── requirements.txt        # Python dependencies
├── README.md              # Detailed documentation
└── QUICKSTART.md          # This file
```

## PostgreSQL Connection Details

- **Host**: 3.111.168.228
- **Port**: 5432
- **User**: postgres
- **Password**: post2@26
- **Database**: postgres (can be changed)

## Available Tools

### list_tables
```bash
# No parameters needed
# Returns: List of all tables in the database
```

### describe_table
```bash
# Parameter: table_name (string)
# Returns: Column details for the specified table
```

### read_schema
```bash
# No parameters needed
# Returns: Complete schema with all tables and columns
```

## Troubleshooting

### Connection Error
If you get a connection error, run `setup_test.py` first to diagnose the issue.

### Module Not Found
Make sure you've installed dependencies:
```bash
pip install -r requirements.txt
```

### Server Not Starting
Check that port 5432 is accessible and PostgreSQL is running on 3.111.168.228

## Next Steps

Once you've verified everything works:
1. Integrate the server with your MCP client
2. Add more tools as needed (e.g., execute_query, insert_data, etc.)
3. Customize the schema queries for your specific needs

For detailed documentation, see [README.md](README.md)
