# Poshmark clients for Crawlora

Official Crawlora client packages for the hosted Poshmark API. Access 8 API endpoints covering fashion listing search, listing details, categories, and public closets from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Poshmark locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Poshmark or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/poshmark`](javascript/README.md)
- Python: [`crawlora-poshmark`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-poshmark`](go.mod)
- Ruby: [`crawlora-poshmark`](ruby/README.md)
- Java: [`net.crawlora:crawlora-poshmark:0.1.0`](java/README.md)
- PHP: [`crawlora/poshmark`](php/README.md)
- Rust: [`crawlora-poshmark`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 8 selected public Poshmark API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
