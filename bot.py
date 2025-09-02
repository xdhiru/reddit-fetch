from dotenv import load_dotenv
import asyncpraw
import os
import asyncio
import logging

load_dotenv()

handler = logging.StreamHandler()
handler.setLevel(logging.DEBUG)
for logger_name in ("asyncpraw", "asyncprawcore"):
    logger = logging.getLogger(logger_name)
    logger.setLevel(logging.DEBUG)
    logger.addHandler(handler)

# credentials
reddit_client_id = os.environ.get('REDDIT_CLIENT_ID')
reddit_client_secret = os.environ.get('REDDIT_CLIENT_SECRET')
reddit_client_password = os.environ.get('REDDIT_CLIENT_PASSWORD')
reddit_client_user_agent = os.environ.get('REDDIT_CLIENT_USER_AGENT')
reddit_client_username = os.environ.get('REDDIT_CLIENT_USERNAME')

async def check_posts():
    reddit_client = asyncpraw.Reddit(
        client_id=reddit_client_id,
        client_secret=reddit_client_secret,
        password=reddit_client_password,
        user_agent=reddit_client_user_agent,
    )

    # Access subreddit
    pcmr_subreddit = await reddit_client.subreddit("pcmasterrace")

    # Fetch new posts
    async for post in pcmr_subreddit.new(limit=10):
        print(post.id)
        print(post.permalink)
        print('')
        await asyncio.sleep(5)

asyncio.run(check_posts())