import asyncpg
from core.config import settings
import logging
from typing import AsyncGenerator, Optional

from fastapi import HTTPException, status

logger = logging.getLogger(__name__)
_pool: Optional[asyncpg.Pool] = None
_last_connection_error: Optional[str] = None


async def init_db() -> bool:
    """Initialize the PostgreSQL pool.

    A missing local database should not prevent the stateless ML endpoints from
    starting during development. Deployments can opt into fail-fast behavior
    with ``DATABASE_REQUIRED=true``.
    """
    global _pool, _last_connection_error
    try:
        _pool = await asyncpg.create_pool(
            settings.DATABASE_URL,
            min_size=2,
            max_size=10,
            command_timeout=60,
        )
        logger.info("Database pool initialized")
        _last_connection_error = None
        return True
    except Exception as e:
        _pool = None
        _last_connection_error = str(e)
        if settings.DATABASE_REQUIRED:
            logger.exception("Database init failed and DATABASE_REQUIRED is enabled")
            raise

        logger.warning(
            "Database init failed; starting with database-backed endpoints disabled: %s",
            e,
        )
        return False


async def close_db() -> None:
    """Close the connection pool when the application shuts down."""
    global _pool
    if _pool is not None:
        await _pool.close()
        _pool = None
        logger.info("Database pool closed")


def database_status() -> dict:
    """Return a safe, credential-free database status for health checks."""
    return {
        "status": "connected" if _pool is not None else "unavailable",
        "required": settings.DATABASE_REQUIRED,
    }


def _database_unavailable() -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        detail=(
            "Database is unavailable. Configure DATABASE_URL and start PostgreSQL, "
            "or use an endpoint that does not require persistent storage."
        ),
    )


async def get_db() -> AsyncGenerator[asyncpg.Connection, None]:
    """Provide a database connection or return a clear 503 response."""
    if _pool is None:
        raise _database_unavailable()

    try:
        async with _pool.acquire() as conn:
            yield conn
    except (asyncpg.PostgresError, OSError) as e:
        logger.warning("Database connection became unavailable: %s", e)
        raise _database_unavailable() from e


async def get_optional_db() -> AsyncGenerator[Optional[asyncpg.Connection], None]:
    """Provide a connection when available, otherwise allow ML-only work to run."""
    if _pool is None:
        yield None
        return

    try:
        async with _pool.acquire() as conn:
            yield conn
    except (asyncpg.PostgresError, OSError) as e:
        logger.warning("Database connection became unavailable: %s", e)
        yield None
