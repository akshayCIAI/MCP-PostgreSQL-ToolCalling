#!/usr/bin/env python3
"""FastMCP PostgreSQL Server with tools for database introspection."""

import psycopg2
import json
from fastmcp import FastMCP


# PostgreSQL connection parameters
DB_CONFIG = {
    "host": "3.111.168.228",
    "user": "postgres",
    "password": "post2@26",
    "database": "moviesdb",
    "port": 5432
}

# Initialize FastMCP server
app = FastMCP("postgres-mcp-server")


def get_db_connection():
    """Establish a PostgreSQL connection."""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except psycopg2.Error as e:
        raise Exception(f"Database connection error: {e}")


@app.tool()
def list_tables() -> str:
    """List all tables in the PostgreSQL database."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        query = """
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        ORDER BY table_name
        """
        cursor.execute(query)
        tables = [row[0] for row in cursor.fetchall()]
        cursor.close()
        conn.close()
        
        return json.dumps({
            "success": True,
            "tables": tables,
            "count": len(tables)
        }, indent=2)
    except Exception as e:
        return json.dumps({
            "success": False,
            "error": str(e)
        }, indent=2)


@app.tool()
def describe_table(table_name: str) -> str:
    """Describe the structure of a specific table (columns, data types, nullable)."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        query = """
        SELECT 
            column_name,
            data_type,
            is_nullable,
            column_default
        FROM information_schema.columns
        WHERE table_schema = 'public' AND table_name = %s
        ORDER BY ordinal_position
        """
        cursor.execute(query, (table_name,))
        columns = cursor.fetchall()
        
        if not columns:
            cursor.close()
            conn.close()
            return json.dumps({
                "success": False,
                "error": f"Table '{table_name}' not found"
            }, indent=2)
        
        column_details = []
        for col_name, data_type, is_nullable, col_default in columns:
            column_details.append({
                "column_name": col_name,
                "data_type": data_type,
                "is_nullable": is_nullable,
                "column_default": col_default
            })
        
        cursor.close()
        conn.close()
        
        return json.dumps({
            "success": True,
            "table_name": table_name,
            "columns": column_details
        }, indent=2)
    except Exception as e:
        return json.dumps({
            "success": False,
            "error": str(e)
        }, indent=2)


@app.tool()
def read_schema() -> str:
    """Read the complete schema of the database with all tables and their columns."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get all tables with their columns
        query = """
        SELECT 
            t.table_name,
            array_agg(
                json_build_object(
                    'column_name', c.column_name,
                    'data_type', c.data_type,
                    'is_nullable', c.is_nullable
                ) ORDER BY c.ordinal_position
            ) as columns
        FROM information_schema.tables t
        LEFT JOIN information_schema.columns c 
            ON t.table_schema = c.table_schema AND t.table_name = c.table_name
        WHERE t.table_schema = 'public'
        GROUP BY t.table_name
        ORDER BY t.table_name
        """
        cursor.execute(query)
        results = cursor.fetchall()
        
        schema = {}
        for table_name, columns in results:
            schema[table_name] = columns if columns else []
        
        cursor.close()
        conn.close()
        
        return json.dumps({
            "success": True,
            "schema": schema
        }, indent=2)
    except Exception as e:
        return json.dumps({
            "success": False,
            "error": str(e)
        }, indent=2)


if __name__ == "__main__":
    app.run()
