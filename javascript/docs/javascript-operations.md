# Crawlora Poshmark JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| poshmark | `poshmark.brand` | `poshmark-brand` | `GET /poshmark/brand/{name}` | `name` (path string required)<br>`max_id` (query string) | `ApiKeyAuth` | `PoshmarkBrandResponse` |  |
| poshmark | `poshmark.brands` | `poshmark-brands` | `GET /poshmark/brands` | none | `ApiKeyAuth` | `PoshmarkBrandsResponse` |  |
| poshmark | `poshmark.categories` | `poshmark-categories` | `GET /poshmark/categories` | none | `ApiKeyAuth` | `PoshmarkCategoriesResponse` |  |
| poshmark | `poshmark.category` | `poshmark-category` | `GET /poshmark/category/{path}` | `path` (path string required)<br>`max_id` (query string) | `ApiKeyAuth` | `PoshmarkCategoryResponse` |  |
| poshmark | `poshmark.closet` | `poshmark-closet` | `GET /poshmark/closet/{username}` | `username` (path string required)<br>`max_id` (query string) | `ApiKeyAuth` | `PoshmarkClosetResponse` |  |
| poshmark | `poshmark.listing` | `poshmark-listing` | `GET /poshmark/listing/{id}` | `id` (path string required) | `ApiKeyAuth` | `PoshmarkListingResponse` |  |
| poshmark | `poshmark.search` | `poshmark-search` | `GET /poshmark/search` | `query` (query string required)<br>`department` (query string)<br>`max_id` (query string)<br>`size` (query Array<string>)<br>`price` (query Array<string>) | `ApiKeyAuth` | `PoshmarkSearchResponse` |  |
| poshmark | `poshmark.trend` | `poshmark-trend` | `GET /poshmark/trend/{id}` | `id` (path string required)<br>`max_id` (query string) | `ApiKeyAuth` | `PoshmarkTrendResponse` |  |
