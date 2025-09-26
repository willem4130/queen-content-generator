"""QueenContentAgentv1 - A minimal Python project."""

import logging

logger = logging.getLogger(__name__)


def main() -> None:
    """Main application entry point."""
    logger.info("🐍 QueenContentAgentv1 is ready!")
    logger.info("✨ Framework will be configured via /1-choose-project command")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
