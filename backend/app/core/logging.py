
import logging
import sys

import logfire

from app.core.config import settings


def configure_logging() -> None:
    logging.basicConfig(
        level=settings.log_level.upper(),
        format="%(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
        force=True,
    )

    # Configure Logfire without sending telemetry externally.
    logfire.configure(
        send_to_logfire=False,
        console=False,
    )


configure_logging()

logger = logging.getLogger("ticketpilot")
