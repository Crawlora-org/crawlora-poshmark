"""Typed Poshmark client for the Crawlora hosted API."""

from .platform import PoshmarkClient, AsyncPoshmarkClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = PoshmarkClient
AsyncClient = AsyncPoshmarkClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Poshmark'
PLATFORM = 'poshmark'
CONTRACT_REVISION = 'sha256:e48572d4630e678fedbb0bb7bfdcafc421220249297fbf5cb69592a3a9c687e5'

__all__ = [
    "PoshmarkClient", "AsyncPoshmarkClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
