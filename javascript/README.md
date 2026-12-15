# @crawlora-org/poshmark — Poshmark API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Poshmark API.
It exposes 8 API endpoints for fashion listing search, listing details, categories, and public closets through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-javascript-homepage). It does not run a browser or scrape Poshmark locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Poshmark or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-javascript-pricing)

## Install

```sh
npm install @crawlora-org/poshmark
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { PoshmarkClient } from "@crawlora-org/poshmark";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PoshmarkClient({ apiKey });
const result1 = await client.search({ query: "denim jacket" });
console.log(result1);
const result2 = await client.categories({});
console.log(result2);
```

The client also exports `Client` as an alias for `PoshmarkClient`. Operation
methods are available directly in camelCase and through the `poshmark`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Poshmark API endpoints

This package exposes each route below as a direct method and through the `poshmark` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
