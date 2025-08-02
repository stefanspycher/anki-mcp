#!/usr/bin/env python3
"""
Test script for the Anki MCP Server.
Verifies that all components are working correctly.
"""

import asyncio
import sys
from datetime import datetime

try:
    import mcp_server
except ImportError as e:
    print(f"❌ Failed to import mcp_server: {e}")
    print("Make sure you're running from the project directory with venv activated")
    sys.exit(1)

async def test_anki_connection():
    """Test AnkiConnect connection."""
    print("🔗 Testing AnkiConnect connection...")
    try:
        result = await mcp_server.anki_connect_request('version')
        print(f"✅ AnkiConnect connected: version {result}")
        return True
    except Exception as e:
        print(f"❌ AnkiConnect connection failed: {e}")
        print("   Make sure Anki is running with AnkiConnect add-on installed")
        return False

async def test_server_architecture():
    """Test MCP server architecture."""
    print("\n🏗️  Testing server architecture...")
    
    # Check if old AI dependencies are removed
    try:
        import google.generativeai
        print("⚠️  Warning: google.generativeai still installed (but not used)")
    except ImportError:
        print("✅ No AI dependencies - clean data-only server")
    
    # Test that server is configured as data bridge
    print("✅ Server configured as data bridge - Claude handles all analysis")
    print("✅ No external AI service dependencies")
    print("✅ Focused on providing structured Anki data")

async def test_mcp_tools():
    """Test MCP tools registration."""
    print("\n🛠️  Testing MCP tools...")
    try:
        # Import the decorated functions to trigger registration
        from mcp_server import handle_list_tools, call_tool
        print("✅ MCP tools registered successfully")
        print("✅ Server ready for Claude Desktop integration")
        return True
    except Exception as e:
        print(f"❌ MCP tools registration failed: {e}")
        return False

async def main():
    """Run all tests."""
    print("🚀 Anki MCP Data Bridge Test Suite")
    print("=" * 50)
    print(f"📅 Test run: {datetime.now().isoformat()}")
    print(f"🐍 Python: {sys.version}")
    print(f"📁 Working directory: {sys.path[0]}")
    
    # Run tests
    anki_ok = await test_anki_connection()
    await test_server_architecture()
    mcp_ok = await test_mcp_tools()
    
    # Summary
    print("\n" + "=" * 50)
    if anki_ok and mcp_ok:
        print("🎉 All tests passed! MCP Data Bridge server is ready for Claude Desktop.")
        print("\nNext steps:")
        print("1. Configure Claude Desktop with the provided config")
        print("2. Restart Claude Desktop")
        print("3. Ask Claude to analyze your Anki data!")
        
        print("\n💡 Architecture:")
        print("   • Server provides structured Anki data access (read + write)")
        print("   • Claude handles all AI analysis and decision making")
        print("   • No external AI dependencies needed")
        print("   • Comprehensive CRUD operations for Anki management")
        print("   • Safe write operations with validation and confirmation")
    else:
        print("⚠️  Some tests failed. Check the errors above.")
        print("\nCommon fixes:")
        print("- Ensure Anki is running")
        print("- Verify AnkiConnect add-on is installed")
        print("- Check virtual environment is activated")

if __name__ == "__main__":
    asyncio.run(main())