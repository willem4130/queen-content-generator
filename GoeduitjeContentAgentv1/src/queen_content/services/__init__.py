# Lazy imports to avoid circular dependencies
__all__ = [
    "BandService",
    "ContentService",
    "TemplateService",
    "UserService",
    "AIClient",
]


def __getattr__(name):
    if name == "BandService":
        from .band import BandService

        return BandService
    if name == "ContentService":
        from .content import ContentService

        return ContentService
    if name == "TemplateService":
        from .template import TemplateService

        return TemplateService
    if name == "UserService":
        from .user import UserService

        return UserService
    if name == "AIClient":
        from .ai_client import AIClient

        return AIClient
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
