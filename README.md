# Anki MCP Data Bridge Setup & Integration Guide

## Overview
This is a **MCP (Model Context Protocol) data bridge** that allows Claude Desktop to access your Anki flashcard data via JSON-RPC over stdin/stdout. The server provides structured data - **Claude handles all analysis**.

## 🚀 Quick Start

1. **Install dependencies**: `pip install -r requirements.txt` (minimal - no AI libraries!)
2. **Install AnkiConnect add-on** in Anki (code: `2055492159`)
3. **Test the server**: `./venv/bin/python test_server.py`
4. **Configure Claude Desktop** with the provided JSON config (no API keys needed!)
5. **Ask Claude**: *"Analyze my Anki decks!"* (Claude gets rich data and provides analysis)

## Architecture
```
Claude Desktop ←→ Anki MCP Data Bridge ←→ AnkiConnect ←→ Anki Application
     (AI Analysis)    (JSON-RPC/stdio)         (Structured Data)
```

**Key Principle**: Server = Data Bridge, Claude = AI Analysis

## ⚠️ Important: This is a data-only server
- **No external AI dependencies** - Claude handles all analysis
- **No API keys required** - Just provides structured Anki data  
- **Faster & more reliable** - No external service calls
- Communicates via **stdin/stdout** using MCP protocol

## 🆕 What's New in This Version

### ✅ **Architectural Improvements**
- **Eliminated external AI dependencies** - No more Gemini API calls or failures
- **Simplified configuration** - No API keys or external service setup required
- **Enhanced reliability** - No more "404 model not found" or quota errors
- **Improved performance** - Direct data access without API round trips

### ✅ **Enhanced Functionality**  
- **6 comprehensive data tools** (upgraded from 4 analysis tools)
- **Richer data structures** with detailed card statistics and metadata
- **Advanced search capabilities** using full Anki search syntax
- **Better error handling** with actionable troubleshooting information

### ✅ **User Experience**
- **Faster responses** - No waiting for external AI processing
- **More detailed data** - Access to all Anki card and deck information  
- **Flexible analysis** - Claude can perform any analysis you request
- **Zero maintenance** - No API keys to manage or renew

## Project Structure
```
anki-mcp/
├── mcp_server.py              # Main MCP data bridge server
├── test_server.py             # Test script for verification
├── config.template.json       # Server configuration template
├── env.template               # Environment variables template
├── claude_desktop_config.json # Example Claude Desktop config
├── requirements.txt           # Minimal Python dependencies (no AI libs)
├── .gitignore                 # Git ignore patterns
├── README.md                  # This comprehensive guide
└── venv/                      # Virtual environment (not in git)
```

## Setup Instructions

### 1. Prerequisites
- **Python 3.8+** installed on your system
- **Anki application** installed and running
- **Claude Desktop** installed
- **AnkiConnect add-on** installed in Anki

### 2. Clone and Install Dependencies
```bash
# Clone or download this project
cd "/path/to/your/anki-mcp-project"

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 3. Install AnkiConnect Add-on
1. Open Anki
2. Go to Tools → Add-ons → Get Add-ons
3. Enter code: `2055492159`
4. Restart Anki
5. Verify it's working by keeping Anki running

### 4. Configure Environment (Optional)

**Environment Variables:**
```bash
# AnkiConnect URL (change if needed, default works for most setups)
export ANKI_CONNECT_URL="http://localhost:8765"
```

**Claude Desktop Configuration:**
Environment variables are set in the Claude Desktop config (shown in step 7 below):

```json
{
  "env": {
    "ANKI_CONNECT_URL": "http://localhost:8765"
  }
}
```

**Note:** No API keys needed! The server only provides structured data - Claude handles all AI analysis.

### 5. Test the Server
```bash
# Make sure Anki is running, then test the server
./venv/bin/python test_server.py
```

Expected output:
```
🎉 All tests passed! MCP server is ready for Claude Desktop.
```

**Note: This is an MCP server - it doesn't run as a standalone HTTP server. It's launched by Claude Desktop when needed.**

### 6. Configure Claude Desktop

**Step 1: Find Your Claude Desktop Config File**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

**Step 2: Add the MCP Server Configuration**
Create or edit the file with this content:

```json
{
  "mcpServers": {
    "anki": {
      "command": "/path/to/your/anki-mcp-project/venv/bin/python",
      "args": ["/path/to/your/anki-mcp-project/mcp_server.py"],
      "cwd": "/path/to/your/anki-mcp-project",
      "env": {
        "ANKI_CONNECT_URL": "http://localhost:8765"
      }
    }
  }
}
```

**⚠️ Important Customizations:**
- **Use absolute paths for everything**: Use full paths for both `"command"` and `"args"`, not relative paths
- Update all paths to match your actual project directory
- **No API keys needed**: Server only provides data, Claude handles analysis

**Step 3: Restart Claude Desktop**
Close Claude Desktop completely and reopen it.

**Step 4: Verify Integration**
Ask Claude: *"Can you help me analyze my Anki decks?"*

Claude should now have access to 6 MCP tools for Anki data retrieval.

## Available MCP Tools

Once configured, Claude Desktop will have access to these 6 comprehensive Anki data tools:

| Tool | Description | Example Usage |
|------|-------------|---------------|
| `get_card_data` | Retrieve detailed information about a specific card | *"Get data for card ID 1234567890"* |
| `get_deck_overview` | Get comprehensive deck statistics and metrics | *"Give me an overview of my Spanish deck"* |
| `get_deck_cards` | Retrieve all cards from a specified deck | *"Get all cards from my Medical Terminology deck"* |
| `get_lapsed_cards` | Get recently failed cards for review | *"Show me cards I failed in the last week"* |
| `search_cards` | Search cards using Anki's search syntax | *"Find all cards tagged 'difficult'"* |
| `list_decks` | List all available decks with basic information | *"What decks do I have?"* |

### 📊 Rich Data Structures

Each tool provides comprehensive, structured data that Claude can analyze. Here's what Claude receives:

#### **Card Data Example** (`get_card_data`)
```json
{
  "card_id": 1234567890,
  "note_id": 1598765432,
  "deck_name": "Spanish Vocabulary",
  "model_name": "Basic",
  "ease_factor": 2.5,
  "interval": 45,
  "reviews": 12,
  "lapses": 2,
  "fields": {
    "Front": "perro",
    "Back": "dog"
  },
  "tags": ["animals", "basic"],
  "due": "2024-03-15",
  "queue": 2
}
```

#### **Deck Overview Example** (`get_deck_overview`)
```json
{
  "deck_name": "Spanish Vocabulary",
  "total_cards": 247,
  "card_distribution": {
    "new": 23,
    "learning": 45,
    "review": 179
  },
  "difficulty_metrics": {
    "avg_ease_factor": 2.3,
    "avg_interval": 28.5,
    "total_lapses": 156,
    "cards_with_lapses": 89
  },
  "sample_cards": [/* 10 representative cards */]
}
```

This detailed data allows Claude to perform sophisticated analysis that was impossible with the old AI-dependent approach.

### Example Conversations with Claude

```
You: "Can you analyze my Spanish vocabulary deck and tell me which cards need improvement?"

Claude: *Uses get_deck_overview and get_deck_cards tools to retrieve data*
"I retrieved data for 247 cards from your Spanish deck. Based on the statistics:
- 15% of cards have ease factors below 2.0 (indicating difficulty)
- 23 cards have been lapsed more than 3 times
- Cards with longest intervals show good retention
Here are the specific cards that need attention..."
```

```
You: "Show me all the cards I failed in the last 7 days so I can review them"

Claude: *Uses get_lapsed_cards tool to retrieve failure data*
"I found 12 cards you failed in the last 7 days. Here's the detailed analysis:
1. Spanish: 'perro' → 'dog' (3 lapses, ease factor: 1.8)
2. French: 'bonjour' → 'hello' (2 lapses, ease factor: 2.1)
Based on the patterns, I recommend..."
```

```
You: "What's in my difficult cards tagged collection?"

Claude: *Uses search_cards tool with query 'tag:difficult'*
"I found 45 cards tagged as 'difficult'. Analysis shows:
- Average ease factor: 1.7 (below optimal 2.5)
- Most are from your Medical Terminology deck
- Common pattern: complex multi-part definitions
Let me suggest some improvements..."
```

### Alternative: Custom MCP Client Integration

**For developers building custom MCP clients:**

```python
import asyncio
import json
from mcp.client import Client
from mcp.client.stdio import stdio_client

async def use_anki_tools():
    # Connect to the MCP server
    async with stdio_client() as (read, write):
        async with Client(read, write) as client:
            # Initialize the connection
            await client.initialize()
            
            # List available tools
            tools = await client.list_tools()
            print("Available tools:", [tool.name for tool in tools])
            
            # Call a tool
            result = await client.call_tool("analyze_card", {"card_id": 1234567890})
            print("Analysis:", result)

# Run the client
asyncio.run(use_anki_tools())
```

**Note:** This requires implementing your own MCP client. Claude Desktop handles this automatically.

## Configuration Options

### 🔧 **Method 1: Configuration File (Recommended)**

1. **Copy the template**:
   ```bash
   cp config.template.json config.json
   ```

2. **Customize `config.json`**:
   ```json
   {
     "anki_connect": {
       "url": "http://localhost:8765",
       "timeout": 30
     },
     "server": {
       "name": "anki-mcp",
       "log_level": "INFO"
     },
     "limits": {
       "max_cards_per_query": 50,
       "max_search_results": 100
     }
   }
   ```

### 🔧 **Method 2: Environment Variables**

1. **Copy the template**:
   ```bash
   cp env.template .env
   ```

2. **Customize `.env`**:
   ```bash
   # AnkiConnect URL (default: http://localhost:8765)
   ANKI_CONNECT_URL=http://localhost:8765
   
   # Optional: Log level (DEBUG, INFO, WARNING, ERROR)
   LOG_LEVEL=INFO
   ```

### 🔧 **Method 3: Direct Environment (No Files)**

Set environment variables directly:
```bash
export ANKI_CONNECT_URL="http://localhost:8765"
export LOG_LEVEL="INFO"
```

### ⚙️ **Configuration Priority**

The server loads configuration in this order (later overrides earlier):
1. **Built-in defaults**
2. **config.json** file (if exists)  
3. **Environment variables** (if set)

### 🛠️ **Available Options**

| Setting | Default | Description |
|---------|---------|-------------|
| `anki_connect.url` | `http://localhost:8765` | AnkiConnect endpoint URL |
| `anki_connect.timeout` | `30` | Request timeout in seconds |
| `server.name` | `anki-mcp` | MCP server name |
| `server.log_level` | `INFO` | Logging level (DEBUG/INFO/WARNING/ERROR) |
| `limits.max_cards_per_query` | `50` | Maximum cards returned per query |
| `limits.max_search_results` | `100` | Maximum search results |

## Troubleshooting

### Test MCP Server Connection
```bash
# Test if server starts and connects to AnkiConnect
./venv/bin/python test_server.py
```

Expected output:
```
🚀 Anki MCP Data Bridge Test Suite
✅ AnkiConnect connected: version 6
✅ Server configured as data bridge - Claude handles all analysis
✅ MCP tools registered successfully
🎉 All tests passed! MCP Data Bridge server is ready for Claude Desktop.
```

### Common Issues

1. **Claude Desktop can't find the server or script**
   - **`spawn ./venv/bin/python ENOENT`**: Use absolute path for `"command"`: `"/path/to/your/anki-mcp-project/venv/bin/python"`
   - **`can't open file '//mcp_server.py'`**: Use absolute path for `"args"`: `["/path/to/your/anki-mcp-project/mcp_server.py"]`
   - **Use absolute paths for everything** - Claude Desktop sometimes has issues with relative paths
   - Check the `cwd` path in your Claude config matches your project directory
   - Verify files exist: `ls -la venv/bin/python` and `ls -la mcp_server.py`

2. **AnkiConnect not found**
   - Make sure Anki is running
   - Verify AnkiConnect add-on is installed and enabled
   - Check AnkiConnect is listening on port 8765

3. **Module not found errors**
   - Ensure virtual environment is properly set up
   - Reinstall dependencies: `pip install -r requirements.txt`
   - Check the Python path in Claude config

4. **Data retrieval errors**
   - **Card not found**: Verify the card ID exists in your Anki collection
   - **Deck not found**: Check deck name spelling and ensure deck exists
   - **Permission errors**: Verify AnkiConnect is properly configured and Anki is running
   - **Large dataset timeouts**: Use limit parameters for large deck queries
   - Server provides detailed error messages for troubleshooting

5. **MCP Protocol errors**
   - Restart Claude Desktop after config changes
   - Check Claude Desktop logs for specific error messages
   - Ensure no other processes are interfering

## Usage Examples

### With Claude Desktop
Once configured, you can ask Claude things like:

```
"Analyze my Spanish deck and tell me which cards need improvement"
"Show me all the cards I failed in the last week"
"Get an overview of my Medical Terminology deck"
"Find all cards with ease factors below 2.0"
"What patterns do you see in my difficult cards?"
```

Claude will automatically use the MCP tools to:
1. Connect to your Anki via AnkiConnect
2. Retrieve structured data about your cards and decks
3. Analyze the data using its AI capabilities
4. Present you with actionable insights and recommendations

## Features

### 🔍 **Comprehensive Card Data**
- **Detailed card information** including content, statistics, and scheduling data
- **Rich metadata** with ease factors, intervals, lapses, and review counts
- **Field-by-field content** with tags and model information

### 📊 **Advanced Deck Analytics** 
- **Complete deck statistics** with card distribution analysis
- **Performance metrics** including average ease factors and intervals
- **Difficulty patterns** and learning progress indicators
- **Sample card analysis** for representative overview

### 🎯 **Powerful Search & Filtering**
- **Flexible card search** using Anki's full search syntax
- **Lapsed card identification** with detailed failure history
- **Deck-specific queries** and cross-deck analysis
- **Customizable result limits** for large datasets

### ⚡ **Fast & Reliable Data Bridge**
- **No external dependencies** - pure Anki data access
- **High-performance queries** with structured JSON responses
- **Robust error handling** with detailed error messages
- **Real-time data** directly from your Anki collection

## Security Notes

- ✅ **No network exposure** - MCP server runs only when invoked by Claude Desktop
- ✅ **Secure communication** - All data exchange via stdin/stdout 
- ✅ **API key protection** - Gemini API key stored in Claude Desktop config
- ✅ **Local operation** - AnkiConnect only accepts localhost connections
- ✅ **No data persistence** - Server doesn't store your Anki data

## Development & Customization

### Adding New Tools
1. **Define the tool** in `@server.list_tools()` decorator:
```python
Tool(
    name="my_new_tool",
    description="Description of what it does",
    inputSchema={
        "type": "object",
        "properties": {"param": {"type": "string"}},
        "required": ["param"]
    }
)
```

2. **Implement the handler** in `@server.call_tool()`:
```python
elif name == "my_new_tool":
    param = arguments.get("param")
    result = await my_new_function(param)
    return [TextContent(type="text", text=json.dumps(result, indent=2))]
```

3. **Test the changes**:
```bash
./venv/bin/python test_server.py
```

4. **Restart Claude Desktop** to pick up changes

### 🎯 **Quick Setup for GitHub Users**

1. **Clone and setup**:
   ```bash
   git clone <your-repo-url> anki-mcp
   cd anki-mcp
   python3 -m venv venv
   source venv/bin/activate  # Linux/macOS
   # or: venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

2. **Configure (choose one)**:
   ```bash
   # Option A: Use config file
   cp config.template.json config.json
   # Edit config.json with your settings
   
   # Option B: Use environment file
   cp env.template .env
   # Edit .env with your settings
   ```

3. **Update Claude Desktop config** with YOUR absolute paths:
   ```json
   {
     "mcpServers": {
       "anki": {
         "command": "/YOUR/PATH/TO/anki-mcp/venv/bin/python",
         "args": ["/YOUR/PATH/TO/anki-mcp/mcp_server.py"],
         "cwd": "/YOUR/PATH/TO/anki-mcp"
       }
     }
   }
   ```

### 🔧 **Customizing the Server**

The server is designed to be configurable without code changes:

- **Performance tuning**: Adjust `max_cards_per_query` in config.json
- **Logging control**: Set `log_level` to DEBUG for troubleshooting
- **Network settings**: Change AnkiConnect URL/timeout for custom setups
- **Custom limits**: Modify search result limits for your needs

For advanced customization, edit `mcp_server.py` to:
- Add new MCP tools for additional Anki data access
- Enhance data structures with additional fields  
- Implement custom error handling or logging

## 📋 Summary: Why This Architecture is Better

### ❌ **Old Approach (Broken)**
```
Your Question → MCP Server → Calls Gemini API → Returns AI Analysis
                    ↓
            Often failed with API errors, quota issues, model changes
```

### ✅ **New Approach (Reliable)**  
```
Your Question → MCP Server → Returns Rich Anki Data → Claude Analyzes
                    ↓
            Always works, rich data, sophisticated analysis
```

### 🎯 **Key Benefits**
- **🚀 Faster**: No external API calls
- **🛡️ More Reliable**: No external dependencies to fail
- **💰 No Costs**: No API usage fees
- **📊 Richer Data**: More detailed information than before
- **🔧 Simpler Setup**: No API keys to manage
- **⚡ Better Analysis**: Claude can perform any analysis you request

**This server now follows proper MCP architecture: data bridge servers provide data, AI assistants provide intelligence.**