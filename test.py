import os
import time
from dotenv import load_dotenv
from hindsight_client import Hindsight
load_dotenv()

hs = Hindsight(base_url=os.getenv("HINDSIGHT_URL"), api_key=os.getenv("HINDSIGHT_API_KEY"))

hs.retain(bank_id="test-bank", content="Alice works at Google")
print("Retained OK")

time.sleep(5)  # Hindsight processes memories in the background

res = hs.recall(bank_id="test-bank", query="Where does Alice work?")
for r in res.results:
    print(r.text)