from .routes.agents import router as agents_router
from .routes.auth import router as auth_router
from .routes.bands import router as bands_router
from .routes.content import router as content_router
from .routes.settings import router as settings_router
from .routes.templates import router as templates_router
from .routes.tones import router as tones_router

__all__ = [
    "agents_router",
    "auth_router",
    "bands_router",
    "content_router",
    "settings_router",
    "templates_router",
    "tones_router",
]
