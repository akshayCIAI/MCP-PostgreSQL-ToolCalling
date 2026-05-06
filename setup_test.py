#!/usr/bin/env python3
"""Quick setup and connection test for PostgreSQL MCP Server."""

import psycopg2
import sys


def test_connection():
    """Test connection to PostgreSQL database."""
    
    db_config = {
        "host": "3.111.168.228",
        "user": "postgres",
        "password": "post2@26",
        "database": "postgres",
        "port": 5432
    }
    
    print("Testing PostgreSQL Connection...")
    print(f"Host: {db_config['host']}")
    print(f"User: {db_config['user']}")
    print(f"Database: {db_config['database']}")
    print(f"Port: {db_config['port']}\n")
    
    try:
        conn = psycopg2.connect(**db_config)
        cursor = conn.cursor()
        
        # Get version
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()
        print("✓ Connection successful!")
        print(f"PostgreSQL Version: {db_version[0]}\n")
        
        # Get table count
        cursor.execute("""
            SELECT COUNT(*) FROM information_schema.tables 
            WHERE table_schema = 'public'
        """)
        table_count = cursor.fetchone()[0]
        print(f"Tables in public schema: {table_count}")
        
        # List tables
        cursor.execute("""
            SELECT table_name FROM information_schema.tables 
            WHERE table_schema = 'public' 
            ORDER BY table_name LIMIT 10
        """)
        tables = cursor.fetchall()
        if tables:
            print("\nFirst 10 tables:")
            for table in tables:
                print(f"  - {table[0]}")
        else:
            print("\nNo tables found in public schema (this is fine, schema might be empty)")
        
        cursor.close()
        conn.close()
        
        print("\n✓ Everything is ready!")
        print("\nNext steps:")
        print("  1. pip install -r requirements.txt")
        print("  2. python postgres_server.py          (in terminal 1)")
        print("  3. python test_client.py               (in terminal 2)")
        
        return True
        
    except psycopg2.OperationalError as e:
        print(f"✗ Connection failed: {e}")
        print("\nPlease check:")
        print("  - PostgreSQL server is running and accessible")
        print("  - Host address is correct: 3.111.168.228")
        print("  - Credentials are correct: postgres/post2@26")
        print("  - Port 5432 is open")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


if __name__ == "__main__":
    success = test_connection()
    sys.exit(0 if success else 1)
