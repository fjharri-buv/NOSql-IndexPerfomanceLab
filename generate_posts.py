import random
from datetime import datetime, timedelta
from faker import Faker
from pymongo import MongoClient
from pymongo import InsertOne

# ---------- CONFIGURATION ----------
MONGO_URI = "YOUR_ATLAS_CONNECTION_STRING"
DATABASE_NAME = "nosql_week6"
COLLECTION_NAME = "posts"
NUM_DOCUMENTS = 200_000
BATCH_SIZE = 1000
# -----------------------------------

fake = Faker()

client = MongoClient(MONGO_URI)
db = client[DATABASE_NAME]
collection = db[COLLECTION_NAME]

# Optional: clear previous data
collection.drop()

tags_pool = [
    "mongodb", "database", "performance", "nosql",
    "python", "cloud", "scaling", "security",
    "aggregation", "indexing"
]

categories = ["tutorial", "announcement", "discussion", "news"]

def random_date():
    start_date = datetime.now() - timedelta(days=730)
    return start_date + timedelta(
        seconds=random.randint(0, 730 * 24 * 60 * 60)
    )

operations = []

for i in range(NUM_DOCUMENTS):

    doc = {
        "user_id": random.randint(1, 5000),
        "username": fake.user_name(),
        "created_at": random_date(),
        "likes": random.randint(0, 500),
        "comments_count": random.randint(0, 50),
        "tags": random.sample(tags_pool, random.randint(2, 4)),
        "is_active": random.choice([True, False]),
        "category": random.choice(categories)
    }

    operations.append(InsertOne(doc))

    if len(operations) == BATCH_SIZE:
        collection.bulk_write(operations)
        operations = []
        print(f"Inserted {i + 1} documents...")

# Insert remaining
if operations:
    collection.bulk_write(operations)

print("Dataset generation complete.")