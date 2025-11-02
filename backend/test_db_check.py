from database import collection
import uuid

key = f"test-{uuid.uuid4().hex[:8]}"
print('Attempting to insert:', key)
res = collection.insert_one({"name": key})
print('Insert acknowledged, inserted_id:', getattr(res, 'inserted_id', None))
found = collection.find_one({"name": key}, {"_id": 0})
print('Found document:', found)
# cleanup
collection.delete_one({"name": key})
print('Cleanup done')
