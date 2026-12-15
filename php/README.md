# Crawlora Poshmark API client for PHP (`crawlora/poshmark`)

This PHP package calls Crawlora's hosted Poshmark API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering fashion listing search, listing details, categories, and public closets. It does not call or scrape Poshmark directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-php-pricing)

## Install

```sh
composer require crawlora/poshmark
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Poshmark\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("poshmark-search", ['query' => 'denim jacket']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 8 API operations.

## Supported Poshmark API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-poshmark). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-poshmark/blob/main/docs/usage.md).
