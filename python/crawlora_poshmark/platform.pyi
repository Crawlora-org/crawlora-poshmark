from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelPoshmarkTrendResponse = TypedDict('ModelPoshmarkTrendResponse', {
    'cover_shot': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'listings': NotRequired[list[ModelPoshmarkListing]],
    'name': NotRequired[str],
    'next_max_id': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelPoshmarkListing = TypedDict('ModelPoshmarkListing', {
    'brand': NotRequired[str],
    'category': NotRequired[str],
    'colors': NotRequired[list[str]],
    'comment_count': NotRequired[int],
    'condition': NotRequired[str],
    'cover_shot': NotRequired[str],
    'created_at': NotRequired[str],
    'department': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'first_available_at': NotRequired[str],
    'id': NotRequired[str],
    'inventory_status': NotRequired[str],
    'like_count': NotRequired[int],
    'original_price': NotRequired[float],
    'pictures': NotRequired[list[str]],
    'price': NotRequired[float],
    'quantity_available': NotRequired[int],
    'seller_display_handle': NotRequired[str],
    'seller_full_name': NotRequired[str],
    'seller_picture_url': NotRequired[str],
    'seller_username': NotRequired[str],
    'share_count': NotRequired[int],
    'size': NotRequired[str],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPoshmarkSearchResponseDoc = TypedDict('ModelPoshmarkSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPoshmarkSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPoshmarkSearchResponse = TypedDict('ModelPoshmarkSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'listings': NotRequired[list[ModelPoshmarkListing]],
    'next_max_id': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelPoshmarkListingResponse = TypedDict('ModelPoshmarkListingResponse', {
    'brand': NotRequired[str],
    'category': NotRequired[str],
    'colors': NotRequired[list[str]],
    'comment_count': NotRequired[int],
    'comments': NotRequired[list[ModelPoshmarkComment]],
    'condition': NotRequired[str],
    'cover_shot': NotRequired[str],
    'created_at': NotRequired[str],
    'department': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'first_available_at': NotRequired[str],
    'id': NotRequired[str],
    'inventory_status': NotRequired[str],
    'like_count': NotRequired[int],
    'original_price': NotRequired[float],
    'pictures': NotRequired[list[str]],
    'price': NotRequired[float],
    'quantity_available': NotRequired[int],
    'seller': NotRequired[ModelPoshmarkSeller],
    'seller_display_handle': NotRequired[str],
    'seller_full_name': NotRequired[str],
    'seller_picture_url': NotRequired[str],
    'seller_username': NotRequired[str],
    'share_count': NotRequired[int],
    'similar_listings': NotRequired[list[ModelPoshmarkListing]],
    'size': NotRequired[str],
    'source_url': NotRequired[str],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPoshmarkSeller = TypedDict('ModelPoshmarkSeller', {
    'cover_shot_url': NotRequired[str],
    'display_handle': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'followers': NotRequired[int],
    'following': NotRequired[int],
    'full_name': NotRequired[str],
    'id': NotRequired[str],
    'items_sold_display': NotRequired[str],
    'last_active_at': NotRequired[str],
    'member_since': NotRequired[str],
    'orders_shipped': NotRequired[int],
    'picture_url': NotRequired[str],
    'posts_count': NotRequired[int],
    'rating_average': NotRequired[float],
    'rating_breakdown': NotRequired[ModelPoshmarkRatingBreakdown],
    'rating_count': NotRequired[int],
    'url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelPoshmarkRatingBreakdown = TypedDict('ModelPoshmarkRatingBreakdown', {
    'five_star': NotRequired[int],
    'four_star': NotRequired[int],
    'one_star': NotRequired[int],
    'three_star': NotRequired[int],
    'two_star': NotRequired[int],
}, total=False)

ModelPoshmarkComment = TypedDict('ModelPoshmarkComment', {
    'comment': NotRequired[str],
    'created_at': NotRequired[str],
    'creator_full_name': NotRequired[str],
    'creator_picture_url': NotRequired[str],
    'creator_username': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
}, total=False)

ModelPoshmarkClosetResponse = TypedDict('ModelPoshmarkClosetResponse', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'listings': NotRequired[list[ModelPoshmarkListing]],
    'next_max_id': NotRequired[str],
    'seller': NotRequired[ModelPoshmarkSeller],
    'source_url': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelPoshmarkCategoryResponse = TypedDict('ModelPoshmarkCategoryResponse', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'listings': NotRequired[list[ModelPoshmarkListing]],
    'next_max_id': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelPoshmarkCategoriesResponseDoc = TypedDict('ModelPoshmarkCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPoshmarkCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPoshmarkCategoriesResponse = TypedDict('ModelPoshmarkCategoriesResponse', {
    'departments': NotRequired[list[ModelPoshmarkDepartmentTaxonomy]],
}, total=False)

ModelPoshmarkDepartmentTaxonomy = TypedDict('ModelPoshmarkDepartmentTaxonomy', {
    'categories': NotRequired[list[ModelPoshmarkCategoryTaxonomyEntry]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
}, total=False)

ModelPoshmarkCategoryTaxonomyEntry = TypedDict('ModelPoshmarkCategoryTaxonomyEntry', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
}, total=False)

ModelPoshmarkBrandsResponseDoc = TypedDict('ModelPoshmarkBrandsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPoshmarkBrandsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPoshmarkBrandsResponse = TypedDict('ModelPoshmarkBrandsResponse', {
    'brands': NotRequired[list[ModelPoshmarkBrandDirectoryEntry]],
    'extras': NotRequired[dict[str, Any]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelPoshmarkBrandDirectoryEntry = TypedDict('ModelPoshmarkBrandDirectoryEntry', {
    'aliases': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPoshmarkBrandResponse = TypedDict('ModelPoshmarkBrandResponse', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'listings': NotRequired[list[ModelPoshmarkListing]],
    'next_max_id': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

PoshmarkBrandResponse = ModelPoshmarkBrandResponse
PoshmarkBrandParams = TypedDict('PoshmarkBrandParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'name': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkBrandsResponse = ModelPoshmarkBrandsResponseDoc
PoshmarkBrandsParams = TypedDict('PoshmarkBrandsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PoshmarkCategoriesResponse = ModelPoshmarkCategoriesResponseDoc
PoshmarkCategoriesParams = TypedDict('PoshmarkCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PoshmarkCategoryResponse = ModelPoshmarkCategoryResponse
PoshmarkCategoryParams = TypedDict('PoshmarkCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkClosetResponse = ModelPoshmarkClosetResponse
PoshmarkClosetParams = TypedDict('PoshmarkClosetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkListingResponse = ModelPoshmarkListingResponse
PoshmarkListingParams = TypedDict('PoshmarkListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

PoshmarkSearchResponse = ModelPoshmarkSearchResponseDoc
PoshmarkSearchParams = TypedDict('PoshmarkSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'department': NotRequired[str],
    'max_id': NotRequired[str],
    'size': NotRequired[list[str]],
    'price': NotRequired[list[str]],
}, total=False)

PoshmarkTrendResponse = ModelPoshmarkTrendResponse
PoshmarkTrendParams = TypedDict('PoshmarkTrendParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

class PoshmarkGroup:
    @overload
    def brand(self, **params: Unpack[PoshmarkBrandStreamParams]) -> BinaryIO: ...
    @overload
    def brand(self, **params: Unpack[PoshmarkBrandTextResponseParams]) -> str: ...
    @overload
    def brand(self, **params: Unpack[PoshmarkBrandDefaultParams]) -> PoshmarkBrandResponse: ...
    @overload
    def brands(self, **params: Unpack[PoshmarkBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[PoshmarkBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[PoshmarkBrandsDefaultParams]) -> PoshmarkBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[PoshmarkCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[PoshmarkCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[PoshmarkCategoriesDefaultParams]) -> PoshmarkCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[PoshmarkCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[PoshmarkCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[PoshmarkCategoryDefaultParams]) -> PoshmarkCategoryResponse: ...
    @overload
    def closet(self, **params: Unpack[PoshmarkClosetStreamParams]) -> BinaryIO: ...
    @overload
    def closet(self, **params: Unpack[PoshmarkClosetTextResponseParams]) -> str: ...
    @overload
    def closet(self, **params: Unpack[PoshmarkClosetDefaultParams]) -> PoshmarkClosetResponse: ...
    @overload
    def listing(self, **params: Unpack[PoshmarkListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[PoshmarkListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[PoshmarkListingDefaultParams]) -> PoshmarkListingResponse: ...
    @overload
    def search(self, **params: Unpack[PoshmarkSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[PoshmarkSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[PoshmarkSearchDefaultParams]) -> PoshmarkSearchResponse: ...
    @overload
    def trend(self, **params: Unpack[PoshmarkTrendStreamParams]) -> BinaryIO: ...
    @overload
    def trend(self, **params: Unpack[PoshmarkTrendTextResponseParams]) -> str: ...
    @overload
    def trend(self, **params: Unpack[PoshmarkTrendDefaultParams]) -> PoshmarkTrendResponse: ...

OperationId = Literal[
    'poshmark-brand',
    'poshmark-brands',
    'poshmark-categories',
    'poshmark-category',
    'poshmark-closet',
    'poshmark-listing',
    'poshmark-search',
    'poshmark-trend',
]

class CrawloraClient:
    poshmark: PoshmarkGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['poshmark-brand'],
        params: PoshmarkBrandParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkBrandResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['poshmark-brands'],
        params: PoshmarkBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkBrandsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['poshmark-categories'],
        params: PoshmarkCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['poshmark-category'],
        params: PoshmarkCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['poshmark-closet'],
        params: PoshmarkClosetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkClosetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['poshmark-listing'],
        params: PoshmarkListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['poshmark-search'],
        params: PoshmarkSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['poshmark-trend'],
        params: PoshmarkTrendParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkTrendResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['poshmark-brand'],
        params: PoshmarkBrandParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkBrandResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['poshmark-brands'],
        params: PoshmarkBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkBrandsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['poshmark-categories'],
        params: PoshmarkCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['poshmark-category'],
        params: PoshmarkCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['poshmark-closet'],
        params: PoshmarkClosetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkClosetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['poshmark-listing'],
        params: PoshmarkListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['poshmark-search'],
        params: PoshmarkSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['poshmark-trend'],
        params: PoshmarkTrendParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PoshmarkTrendResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class PoshmarkClient(CrawloraClient):
    def __enter__(self) -> PoshmarkClient: ...
    @overload
    def brand(self, **params: Unpack[PoshmarkBrandStreamParams]) -> BinaryIO: ...
    @overload
    def brand(self, **params: Unpack[PoshmarkBrandTextResponseParams]) -> str: ...
    @overload
    def brand(self, **params: Unpack[PoshmarkBrandDefaultParams]) -> PoshmarkBrandResponse: ...
    @overload
    def brands(self, **params: Unpack[PoshmarkBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[PoshmarkBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[PoshmarkBrandsDefaultParams]) -> PoshmarkBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[PoshmarkCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[PoshmarkCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[PoshmarkCategoriesDefaultParams]) -> PoshmarkCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[PoshmarkCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[PoshmarkCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[PoshmarkCategoryDefaultParams]) -> PoshmarkCategoryResponse: ...
    @overload
    def closet(self, **params: Unpack[PoshmarkClosetStreamParams]) -> BinaryIO: ...
    @overload
    def closet(self, **params: Unpack[PoshmarkClosetTextResponseParams]) -> str: ...
    @overload
    def closet(self, **params: Unpack[PoshmarkClosetDefaultParams]) -> PoshmarkClosetResponse: ...
    @overload
    def listing(self, **params: Unpack[PoshmarkListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[PoshmarkListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[PoshmarkListingDefaultParams]) -> PoshmarkListingResponse: ...
    @overload
    def search(self, **params: Unpack[PoshmarkSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[PoshmarkSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[PoshmarkSearchDefaultParams]) -> PoshmarkSearchResponse: ...
    @overload
    def trend(self, **params: Unpack[PoshmarkTrendStreamParams]) -> BinaryIO: ...
    @overload
    def trend(self, **params: Unpack[PoshmarkTrendTextResponseParams]) -> str: ...
    @overload
    def trend(self, **params: Unpack[PoshmarkTrendDefaultParams]) -> PoshmarkTrendResponse: ...

class AsyncPoshmarkClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncPoshmarkClient: ...
    poshmark: _AsyncPoshmarkGroup
    @overload
    async def brand(self, **params: Unpack[PoshmarkBrandStreamParams]) -> BinaryIO: ...
    @overload
    async def brand(self, **params: Unpack[PoshmarkBrandTextResponseParams]) -> str: ...
    @overload
    async def brand(self, **params: Unpack[PoshmarkBrandDefaultParams]) -> PoshmarkBrandResponse: ...
    @overload
    async def brands(self, **params: Unpack[PoshmarkBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[PoshmarkBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[PoshmarkBrandsDefaultParams]) -> PoshmarkBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[PoshmarkCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[PoshmarkCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[PoshmarkCategoriesDefaultParams]) -> PoshmarkCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[PoshmarkCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[PoshmarkCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[PoshmarkCategoryDefaultParams]) -> PoshmarkCategoryResponse: ...
    @overload
    async def closet(self, **params: Unpack[PoshmarkClosetStreamParams]) -> BinaryIO: ...
    @overload
    async def closet(self, **params: Unpack[PoshmarkClosetTextResponseParams]) -> str: ...
    @overload
    async def closet(self, **params: Unpack[PoshmarkClosetDefaultParams]) -> PoshmarkClosetResponse: ...
    @overload
    async def listing(self, **params: Unpack[PoshmarkListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[PoshmarkListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[PoshmarkListingDefaultParams]) -> PoshmarkListingResponse: ...
    @overload
    async def search(self, **params: Unpack[PoshmarkSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[PoshmarkSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[PoshmarkSearchDefaultParams]) -> PoshmarkSearchResponse: ...
    @overload
    async def trend(self, **params: Unpack[PoshmarkTrendStreamParams]) -> BinaryIO: ...
    @overload
    async def trend(self, **params: Unpack[PoshmarkTrendTextResponseParams]) -> str: ...
    @overload
    async def trend(self, **params: Unpack[PoshmarkTrendDefaultParams]) -> PoshmarkTrendResponse: ...

class _AsyncPoshmarkGroup:
    @overload
    async def brand(self, **params: Unpack[PoshmarkBrandStreamParams]) -> BinaryIO: ...
    @overload
    async def brand(self, **params: Unpack[PoshmarkBrandTextResponseParams]) -> str: ...
    @overload
    async def brand(self, **params: Unpack[PoshmarkBrandDefaultParams]) -> PoshmarkBrandResponse: ...
    @overload
    async def brands(self, **params: Unpack[PoshmarkBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[PoshmarkBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[PoshmarkBrandsDefaultParams]) -> PoshmarkBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[PoshmarkCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[PoshmarkCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[PoshmarkCategoriesDefaultParams]) -> PoshmarkCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[PoshmarkCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[PoshmarkCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[PoshmarkCategoryDefaultParams]) -> PoshmarkCategoryResponse: ...
    @overload
    async def closet(self, **params: Unpack[PoshmarkClosetStreamParams]) -> BinaryIO: ...
    @overload
    async def closet(self, **params: Unpack[PoshmarkClosetTextResponseParams]) -> str: ...
    @overload
    async def closet(self, **params: Unpack[PoshmarkClosetDefaultParams]) -> PoshmarkClosetResponse: ...
    @overload
    async def listing(self, **params: Unpack[PoshmarkListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[PoshmarkListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[PoshmarkListingDefaultParams]) -> PoshmarkListingResponse: ...
    @overload
    async def search(self, **params: Unpack[PoshmarkSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[PoshmarkSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[PoshmarkSearchDefaultParams]) -> PoshmarkSearchResponse: ...
    @overload
    async def trend(self, **params: Unpack[PoshmarkTrendStreamParams]) -> BinaryIO: ...
    @overload
    async def trend(self, **params: Unpack[PoshmarkTrendTextResponseParams]) -> str: ...
    @overload
    async def trend(self, **params: Unpack[PoshmarkTrendDefaultParams]) -> PoshmarkTrendResponse: ...

PoshmarkBrandDefaultParams = TypedDict('PoshmarkBrandDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'name': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkBrandTextResponseParams = TypedDict('PoshmarkBrandTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'name': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkBrandStreamParams = TypedDict('PoshmarkBrandStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'name': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkBrandsDefaultParams = TypedDict('PoshmarkBrandsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PoshmarkBrandsTextResponseParams = TypedDict('PoshmarkBrandsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PoshmarkBrandsStreamParams = TypedDict('PoshmarkBrandsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PoshmarkCategoriesDefaultParams = TypedDict('PoshmarkCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PoshmarkCategoriesTextResponseParams = TypedDict('PoshmarkCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PoshmarkCategoriesStreamParams = TypedDict('PoshmarkCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PoshmarkCategoryDefaultParams = TypedDict('PoshmarkCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkCategoryTextResponseParams = TypedDict('PoshmarkCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkCategoryStreamParams = TypedDict('PoshmarkCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkClosetDefaultParams = TypedDict('PoshmarkClosetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkClosetTextResponseParams = TypedDict('PoshmarkClosetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkClosetStreamParams = TypedDict('PoshmarkClosetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkListingDefaultParams = TypedDict('PoshmarkListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

PoshmarkListingTextResponseParams = TypedDict('PoshmarkListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

PoshmarkListingStreamParams = TypedDict('PoshmarkListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

PoshmarkSearchDefaultParams = TypedDict('PoshmarkSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'department': NotRequired[str],
    'max_id': NotRequired[str],
    'size': NotRequired[list[str]],
    'price': NotRequired[list[str]],
}, total=False)

PoshmarkSearchTextResponseParams = TypedDict('PoshmarkSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'department': NotRequired[str],
    'max_id': NotRequired[str],
    'size': NotRequired[list[str]],
    'price': NotRequired[list[str]],
}, total=False)

PoshmarkSearchStreamParams = TypedDict('PoshmarkSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'department': NotRequired[str],
    'max_id': NotRequired[str],
    'size': NotRequired[list[str]],
    'price': NotRequired[list[str]],
}, total=False)

PoshmarkTrendDefaultParams = TypedDict('PoshmarkTrendDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkTrendTextResponseParams = TypedDict('PoshmarkTrendTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

PoshmarkTrendStreamParams = TypedDict('PoshmarkTrendStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)
