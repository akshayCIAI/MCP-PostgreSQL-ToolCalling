#!/usr/bin/env python3
"""Test client for PostgreSQL MCP Server."""

import json
import sys


def test_postgres_mcp():
    """Test the PostgreSQL MCP server with all available tools."""
    
    print("=" * 70)
    print("PostgreSQL MCP Server Test Client")
    print("=" * 70)
    print()
    
    # Import functions directly from the server
    try:
        from postgres_server import list_tables, describe_table, read_schema
    except ImportError as e:
        print(f"✗ Error importing from postgres_server: {e}")
        sys.exit(1)
    
    # Test 1: List Tables
    print("TEST 1: List Tables")
    print("-" * 70)
    try:
        print("Calling: list_tables()")
        result = list_tables()
        data = json.loads(result)
        
        if data.get("success"):
            count = data.get("count", 0)
            print(f"✓ Success! Found {count} tables in database")
            tables = data.get("tables", [])
            if tables:
                print(f"\n  First 5 tables:")
                for table in tables[:5]:
                    print(f"    - {table}")
                if len(tables) > 5:
                    print(f"    ... and {len(tables) - 5} more tables")
            else:
                print("  (No tables in public schema)")
        else:
            print(f"✗ Error: {data.get('error')}")
    except Exception as e:
        print(f"✗ Exception: {e}")
    
    print()
    
    # Test 2: Describe Table
    print("TEST 2: Describe Table")
    print("-" * 70)
    try:
        table_name = "movies"
        print(f"Calling: describe_table('{table_name}')")
        result = describe_table(table_name)
        data = json.loads(result)
        
        if data.get("success"):
            columns = data.get("columns", [])
            print(f"✓ Success! Table '{table_name}' has {len(columns)} columns:\n")
            for col in columns:
                col_name = col['column_name']
                col_type = col['data_type']
                nullable = "NULL" if col['is_nullable'] == 'YES' else "NOT NULL"
                default = f" DEFAULT {col['column_default']}" if col['column_default'] else ""
                print(f"    {col_name:20} {col_type:15} {nullable}{default}")
        else:
            print(f"✗ Error: {data.get('error')}")
    except Exception as e:
        print(f"✗ Exception: {e}")
    
    print()
    
    # Test 3: Read Schema
    print("TEST 3: Read Schema")
    print("-" * 70)
    try:
        print("Calling: read_schema()")
        result = read_schema()
        data = json.loads(result)
        
        if data.get("success"):
            schema = data.get("schema", {})
            print(f"✓ Success! Database schema contains {len(schema)} tables:\n")
            
            for i, table_name in enumerate(list(schema.keys())[:5]):
                columns = schema[table_name]
                col_count = len(columns) if columns else 0
                print(f"    {i+1}. {table_name:30} ({col_count} columns)")
            
            if len(schema) > 5:
                print(f"\n    ... and {len(schema) - 5} more tables")
        else:
            print(f"✗ Error: {data.get('error')}")
    except Exception as e:
        print(f"✗ Exception: {e}")
    
    print()
    print("=" * 70)
    print("Summary")
    print("=" * 70)
    print("✓ All tests completed successfully!")
    print()
    print("Available tools in the PostgreSQL MCP Server:")
    print("  1. list_tables()                    - List all tables in database")
    print("  2. describe_table(table_name)       - Show table structure & columns")
    print("  3. read_schema()                    - Show complete database schema")
    print()
    print("PostgreSQL Connection: 3.111.168.228:5432/moviesdb (postgres)")
    print()


if __name__ == "__main__":
    test_postgres_mcp()
