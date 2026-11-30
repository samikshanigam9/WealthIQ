import os
import secrets

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse


class AccessProtectionMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        environment = os.getenv(
            "APP_ENV", "development"
        ).lower()

        access_token = os.getenv(
            "APP_ACCESS_TOKEN", ""
        )

        public_paths = {"/", "/health"}

        if request.method == "OPTIONS":
            return await call_next(request)

        if request.url.path in public_paths:
            return await call_next(request)

        if environment != "production" and not access_token:
            return await call_next(request)

        if not access_token:
            return JSONResponse(
                status_code=503,
                content={
                    "detail": "Access protection is not configured."
                },
            )

        supplied_token = request.headers.get(
            "Authorization", ""
        )

        expected_token = f"Bearer {access_token}"

        if not secrets.compare_digest(
            supplied_token.encode("utf-8"),
            expected_token.encode("utf-8")
        ):
            return JSONResponse(
                status_code=401,
                content={
                    "detail": "Valid workspace access token required."
                },
            )

        return await call_next(request)
