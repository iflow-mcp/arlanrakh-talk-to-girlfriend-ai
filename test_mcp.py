import sys
import asyncio

# Mock environment variables
import os
os.environ['TELEGRAM_API_ID'] = '123456'
os.environ['TELEGRAM_API_HASH'] = 'test_hash'
os.environ['TELEGRAM_SESSION_NAME'] = 'test_session'

# Import main
from mcp.server.fastmcp import FastMCP

# Create a mock Telegram client
class MockTelegramClient:
    async def get_dialogs(self):
        return []
    async def get_entity(self, entity_id):
        class MockEntity:
            id = 12345
            title = "Test Chat"
            first_name = "Test"
        return MockEntity()
    async def get_messages(self, entity, limit=20, add_offset=0):
        return []
    async def send_message(self, entity, message, schedule=None):
        return None
    async def __call__(self, request):
        return None

# Import and patch
import main
main.client = MockTelegramClient()

# Test FastMCP
async def test():
    print("Testing FastMCP...")
    try:
        # Get tools
        if hasattr(main.mcp, '_tools'):
            tools = main.mcp._tools
            print(f"Found {len(tools)} tools")
            for name in list(tools.keys())[:10]:
                print(f"  - {name}")
        else:
            print("No _tools attribute")
            
        # Try to get the server
        if hasattr(main.mcp, 'get_mcp_server'):
            server = main.mcp.get_mcp_server()
            print(f"Got MCP server: {server}")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

asyncio.run(test())
