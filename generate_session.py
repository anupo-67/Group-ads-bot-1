# Ye sirf APNE PC par ek baar chalana hai (Render par nahi)
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

API_ID = int(input("API_ID: "))
API_HASH = input("API_HASH: ")

with TelegramClient(StringSession(), API_ID, API_HASH) as client:
    print("\n=== SESSION_STRING (isse secret rakhna) ===\n")
    print(client.session.save())
