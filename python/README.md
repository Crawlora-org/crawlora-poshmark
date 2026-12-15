# crawlora-poshmark — Poshmark API client for Python

Python client for Crawlora's hosted Poshmark API. It exposes 8 API endpoints covering fashion listing search, listing details, categories, and public closets. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-python-homepage); the package does not run a browser or scrape
Poshmark locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Poshmark or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-python-pricing)

## Install

```sh
python -m pip install crawlora-poshmark
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_poshmark import PoshmarkClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PoshmarkClient(api_key=api_key) as client:
    result_1 = client.search(query='denim jacket')
    print(result_1)
    result_2 = client.categories()
    print(result_2)
```

The package also exports `Client` as an alias for `PoshmarkClient`. Operation
methods are available directly in snake_case and through the `poshmark`
group. The async package client is `AsyncPoshmarkClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_poshmark import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(query='denim jacket')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/examples/python.py) for a complete usage example.

## Supported Poshmark API endpoints

This package exposes every route below through direct snake_case methods and the `poshmark` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/poshmark/brand/{name}` | `poshmark-brand` | Browse Poshmark listings by brand |
| `GET` | `/poshmark/brands` | `poshmark-brands` | Get the full Poshmark brand directory |
| `GET` | `/poshmark/categories` | `poshmark-categories` | Get the Poshmark department/category browse taxonomy |
| `GET` | `/poshmark/category/{path}` | `poshmark-category` | Browse Poshmark listings by category |
| `GET` | `/poshmark/closet/{username}` | `poshmark-closet` | Get Poshmark seller closet (storefront) |
| `GET` | `/poshmark/listing/{id}` | `poshmark-listing` | Get Poshmark listing detail |
| `GET` | `/poshmark/search` | `poshmark-search` | Search Poshmark listings |
| `GET` | `/poshmark/trend/{id}` | `poshmark-trend` | Browse a Poshmark trend/showroom collection |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
