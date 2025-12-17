import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

mongo_URL=os.getenv("MONGO_URI")

client=AsyncIOMotorClient(mongo_URL)
db=client.pizza_fastapi
