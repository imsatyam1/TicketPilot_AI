
import logging
import re
import time
import uuid

from starlette.types import ASGIApp, Receive, Scope, Send

logger = logging.getLogger("ticketpilot.request")

REQUEST_ID_PATTERN = re.compile(r"^[a-zA-Z0-9._-]{1,64}$")


class RequestCorrelationMiddleware:
    def __init__(self, app: ASGIApp):
        self.app = app

    async def __call__(
        self,
        scope: Scope,
        receive: Receive,
        send: Send,
    ) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        headers = dict(scope.get("headers", []))

        incoming_id = headers.get(
            b"x-request-id", b""
        ).decode("ascii", errors="ignore")

        request_id = (
            incoming_id
            if REQUEST_ID_PATTERN.fullmatch(incoming_id)
            else str(uuid.uuid4())
        )

        start_time = time.perf_counter()
        status_code = 500

        async def send_with_request_id(message):
            nonlocal status_code

            if message["type"] == "http.response.start":
                status_code = message["status"]

                response_headers = list(
                    message.get("headers", [])
                )

                response_headers.append(
                    (b"x-request-id", request_id.encode("ascii"))
                )

                message["headers"] = response_headers

            await send(message)

        try:
            await self.app(
                scope,
                receive,
                send_with_request_id,
            )

        except Exception:
            logger.exception(
                "request_failed request_id=%s method=%s path=%s",
                request_id,
                scope["method"],
                scope["path"],
            )
            raise

        finally:
            duration_ms = round(
                (time.perf_counter() - start_time) * 1000, 2
            )

            logger.info(
                "request_completed request_id=%s method=%s "
                "path=%s status_code=%s duration_ms=%s",
                request_id,
                scope["method"],
                scope["path"],
                status_code,
                duration_ms,
            )
