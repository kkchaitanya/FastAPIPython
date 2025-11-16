from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
client = AsyncIOMotorClient(MONGO_URI)
db = client["GenAITraning"]
euron_data = db["Testing"]

app = FastAPI()


class eurondata(BaseModel):
    name: str
    phone: int
    city: str
    course: str
    
@app.post("/euron/insert")    
async def euron_data_insert_helper(data:eurondata):
    result  = await euron_data.insert_one(data.dict())
    return str(result.inserted_id)

@app.get("/euron/{id}")
async def get_euron_data(id: str):
    data = await euron_data.find_one({"_id": ObjectId(id)})
    if data:
        data["id"] = str(data["_id"])
        del data["_id"]
        return data
    else:
        raise HTTPException(status_code=404, detail="Data not found")   

def euron_helper(doc):
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc


@app.get("/euron/getdata")
async def get_euron_data():
    iterms = []
    cursor = euron_data.find({})
    async for document in cursor:
        iterms.append(euron_helper(document))
    return iterms

