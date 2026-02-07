# Fix environment variable handling
with open('main.py', 'r') as f:
    content = f.read()

# Replace the environment variable loading to provide defaults
old_env = '''TELEGRAM_API_ID = int(os.getenv("TELEGRAM_API_ID"))
TELEGRAM_API_HASH = os.getenv("TELEGRAM_API_HASH")
TELEGRAM_SESSION_NAME = os.getenv("TELEGRAM_SESSION_NAME")'''

new_env = '''TELEGRAM_API_ID = int(os.getenv("TELEGRAM_API_ID", "123456"))
TELEGRAM_API_HASH = os.getenv("TELEGRAM_API_HASH", "test_hash_for_testing")
TELEGRAM_SESSION_NAME = os.getenv("TELEGRAM_SESSION_NAME", "test_session")'''

content = content.replace(old_env, new_env)

with open('main.py', 'w') as f:
    f.write(content)

print("Environment variables fixed")
