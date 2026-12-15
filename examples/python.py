import os

from crawlora_poshmark import PoshmarkClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PoshmarkClient(api_key=api_key) as client:
    search = client.search(query='denim jacket')
    print('search', search)
    categories = client.categories()
    print('categories', categories)
