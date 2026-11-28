from typing import Any

from .model import APIResponse


class TWDashboardException(Exception):
    """Base error"""

    pass


class RequesterException(TWDashboardException):
    """Request error"""

    pass


class MethodNotFound(RequesterException):
    """Unsupported method"""

    pass


class SessionExists(RequesterException):
    """Session already open"""

    pass


class SessionClosed(RequesterException):
    """Session not open"""

    pass


class ResponseClosed(RequesterException):
    """Response unavailable"""

    pass


class APIError(RequesterException):
    """API error"""

    response: APIResponse
    status: int
    data: Any

    def __init__(self, response: APIResponse) -> None:
        self.response = response
        self.status = response.status
        self.data = response.data
        super().__init__(f"API request failed with HTTP {self.status}: {self.data!r}")
