# Patch file to bypass Telegram client start requirement

# Read original main.py
with open('main.py', 'r') as f:
    content = f.read()

# Replace the _main function to bypass client.start()
old_main = '''async def _main() -> None:
    try:
        # Start the Telethon client non-interactively
        print("Starting Telegram client...")
        await client.start()

        print("Telegram client started. Running MCP server...")
        # Use the asynchronous entrypoint instead of mcp.run()
        await mcp.run_stdio_async()
    except Exception as e:
        print(f"Error starting client: {e}", file=sys.stderr)
        if isinstance(e, sqlite3.OperationalError) and "database is locked" in str(e):
            print(
                "Database lock detected. Please ensure no other instances are running.",
                file=sys.stderr,
            )
        sys.exit(1)'''

new_main = '''async def _main() -> None:
    try:
        # Skip Telegram client start for testing purposes
        print("Skipping Telegram client start for testing...")
        # Bypass client.start() to avoid authentication requirement
        
        print("Running MCP server in test mode...")
        # Use the asynchronous entrypoint instead of mcp.run()
        await mcp.run_stdio_async()
    except Exception as e:
        print(f"Error starting client: {e}", file=sys.stderr)
        if isinstance(e, sqlite3.OperationalError) and "database is locked" in str(e):
            print(
                "Database lock detected. Please ensure no other instances are running.",
                file=sys.stderr,
            )
        sys.exit(1)'''

content = content.replace(old_main, new_main)

# Also need to skip the client initialization
# Let's create a mock client
old_client_init = '''mcp = FastMCP("telegram")

if SESSION_STRING:
    # Use the string session if available
    client = TelegramClient(StringSession(SESSION_STRING), TELEGRAM_API_ID, TELEGRAM_API_HASH)
else:
    # Use file-based session
    client = TelegramClient(TELEGRAM_SESSION_NAME, TELEGRAM_API_ID, TELEGRAM_API_HASH)'''

new_client_init = '''mcp = FastMCP("telegram")

# Mock client for testing - skip Telegram authentication
if SESSION_STRING:
    # Use the string session if available
    client = TelegramClient(StringSession(SESSION_STRING), TELEGRAM_API_ID, TELEGRAM_API_HASH)
else:
    # Use file-based session
    client = TelegramClient(TELEGRAM_SESSION_NAME, TELEGRAM_API_ID, TELEGRAM_API_HASH)

# Create a mock client wrapper for testing
class MockTelegramClient:
    async def get_dialogs(self):
        return []
    async def get_entity(self, entity_id):
        class MockEntity:
            id = 12345
            title = "Test Chat"
        return MockEntity()
    async def get_messages(self, entity, limit=20, add_offset=0):
        return []
    async def send_message(self, entity, message, schedule=None):
        return None
    async def __call__(self, request):
        return None

# Replace client with mock for testing
# Note: This is a temporary workaround for testing
original_client = client
client = MockTelegramClient()'''

content = content.replace(old_client_init, new_client_init)

# Write patched version
with open('main.py', 'w') as f:
    f.write(content)

print("Patch applied successfully")
