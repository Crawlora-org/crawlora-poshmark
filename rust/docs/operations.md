# Crawlora Poshmark Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| poshmark | `poshmark.brand` | `poshmark-brand` | `GET /poshmark/brand/{name}` | `name` (path String required)<br>`max_id` (query String) | `ApiKeyAuth` | `PoshmarkBrandResponse` |  |
| poshmark | `poshmark.brands` | `poshmark-brands` | `GET /poshmark/brands` | none | `ApiKeyAuth` | `PoshmarkBrandsResponse` |  |
| poshmark | `poshmark.categories` | `poshmark-categories` | `GET /poshmark/categories` | none | `ApiKeyAuth` | `PoshmarkCategoriesResponse` |  |
| poshmark | `poshmark.category` | `poshmark-category` | `GET /poshmark/category/{path}` | `path` (path String required)<br>`max_id` (query String) | `ApiKeyAuth` | `PoshmarkCategoryResponse` |  |
| poshmark | `poshmark.closet` | `poshmark-closet` | `GET /poshmark/closet/{username}` | `username` (path String required)<br>`max_id` (query String) | `ApiKeyAuth` | `PoshmarkClosetResponse` |  |
| poshmark | `poshmark.listing` | `poshmark-listing` | `GET /poshmark/listing/{id}` | `id` (path String required) | `ApiKeyAuth` | `PoshmarkListingResponse` |  |
| poshmark | `poshmark.search` | `poshmark-search` | `GET /poshmark/search` | `query` (query String required)<br>`department` (query String)<br>`max_id` (query String)<br>`size` (query Vec<String>)<br>`price` (query Vec<String>) | `ApiKeyAuth` | `PoshmarkSearchResponse` |  |
| poshmark | `poshmark.trend` | `poshmark-trend` | `GET /poshmark/trend/{id}` | `id` (path String required)<br>`max_id` (query String) | `ApiKeyAuth` | `PoshmarkTrendResponse` |  |
