# Crawlora Poshmark API client for Ruby (`crawlora-poshmark`)

This Ruby gem calls Crawlora's hosted Poshmark API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering fashion listing search, listing details, categories, and public closets; it does not call or scrape Poshmark directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-ruby-pricing)

## Install

```ruby
gem "crawlora-poshmark"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/poshmark"

client = Crawlora::Poshmark::Client.new
result = client.request("poshmark-search", JSON.parse("{\"query\": \"denim jacket\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 8 API operations.

```ruby
client = Crawlora::Poshmark::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Poshmark API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-poshmark) for account setup, the API operation reference, and release history.
