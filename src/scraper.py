import os
import json
import logging
import asyncio
from datetime import datetime
from telethon import TelegramClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
API_ID = os.getenv('TELEGRAM_API_ID')
API_HASH = os.getenv('TELEGRAM_API_HASH')
PHONE = os.getenv('TELEGRAM_PHONE')

# Setup logging
logging.basicConfig(level=logging.INFO, filename='logs/scraper.log', 
                    format='%(asctime)s - %(levelname)s - %(message)s')

# Channels to scrape
CHANNELS = ['CheMed', 'LobeliaCosmetics', 'TikvahPharma']

async def scrape_channels():
    client = TelegramClient('session_name', API_ID, API_HASH)
    await client.start(phone=PHONE)
    
    for channel_username in CHANNELS:
        try:
            channel = await client.get_entity(channel_username)
            messages = []
            
            async for message in client.iter_messages(channel, limit=100):
                msg_data = {
                    "message_id": message.id,
                    "channel_name": channel_username,
                    "message_date": str(message.date),
                    "message_text": message.text,
                    "has_media": message.media is not None,
                    "views": message.views,
                    "forwards": message.forwards
                }
                
                # Download Image if present
                if message.media:
                    date_str = message.date.strftime('%Y-%m-%d')
                    img_dir = f"data/raw/images/{channel_username}"
                    os.makedirs(img_dir, exist_ok=True)
                    await client.download_media(message, f"{img_dir}/{message.id}.jpg")
                
                messages.append(msg_data)
            
            # Save to JSON
            date_folder = datetime.now().strftime('%Y-%m-%d')
            os.makedirs(f"data/raw/telegram_messages/{date_folder}", exist_ok=True)
            output_file = f"data/raw/telegram_messages/{date_folder}/{channel_username}.json"
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(messages, f, indent=4, ensure_ascii=False)
            
            logging.info(f"Successfully scraped {channel_username}")
            print(f"Scraped {channel_username} and saved to {output_file}")
            
        except Exception as e:
            logging.error(f"Error scraping {channel_username}: {str(e)}")
            print(f"Error scraping {channel_username}. Check logs/scraper.log")

    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(scrape_channels())