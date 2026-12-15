# Poshmark API endpoint reference and client usage

This reference lists all 8 public Poshmark API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/poshmark`, `crawlora-poshmark`, and `crawlora-poshmark` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Poshmark locally; Crawlora is independent from and not endorsed by Poshmark or its owners.

The package tracks the public API contract revision `sha256:e48572d4630e678fedbb0bb7bfdcafc421220249297fbf5cb69592a3a9c687e5` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `poshmark`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `brand` | `brand` | `poshmark.brand` | `GET /poshmark/brand/{name}` | `name` (path, required), `max_id` (query, optional) | Browse Poshmark listings by brand |
| `brands` | `brands` | `poshmark.brands` | `GET /poshmark/brands` | — | Get the full Poshmark brand directory |
| `categories` | `categories` | `poshmark.categories` | `GET /poshmark/categories` | — | Get the Poshmark department/category browse taxonomy |
| `category` | `category` | `poshmark.category` | `GET /poshmark/category/{path}` | `path` (path, required), `max_id` (query, optional) | Browse Poshmark listings by category |
| `closet` | `closet` | `poshmark.closet` | `GET /poshmark/closet/{username}` | `username` (path, required), `max_id` (query, optional) | Get Poshmark seller closet (storefront) |
| `listing` | `listing` | `poshmark.listing` | `GET /poshmark/listing/{id}` | `id` (path, required) | Get Poshmark listing detail |
| `search` | `search` | `poshmark.search` | `GET /poshmark/search` | `query` (query, required), `department` (query, optional), `max_id` (query, optional), `size` (query, optional), `price` (query, optional) | Search Poshmark listings |
| `trend` | `trend` | `poshmark.trend` | `GET /poshmark/trend/{id}` | `id` (path, required), `max_id` (query, optional) | Browse a Poshmark trend/showroom collection |

## Client forms

- JavaScript: import `PoshmarkClient` (also exported as `Client`) from `@crawlora-org/poshmark`; use `new PoshmarkClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `PoshmarkClient` (also exported as `Client`) from `crawlora_poshmark`; use `with PoshmarkClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncPoshmarkClient`, used with `async with` and `await`.
- Rust: add `crawlora-poshmark` with Cargo; import `Client` and the generated operation parameter struct, then call `client.poshmark.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
