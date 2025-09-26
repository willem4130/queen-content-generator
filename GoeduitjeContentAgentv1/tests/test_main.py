"""Tests for main module."""

import importlib
import os
import sys
import tomllib

import pytest


def test_main_module_import() -> None:
    """Test that main module can be imported."""
    try:
        # Import the actual main module (PROJECT_NAME with underscores)
        module_name = "QueenContentAgentv1".replace("-", "_")
        main_module = importlib.import_module(f"{module_name}.main")
        assert hasattr(main_module, "main")
        assert callable(main_module.main)
    except ImportError:
        pytest.skip("Main module not found - expected for template projects")


def test_example_functionality() -> None:
    """Example test for project functionality."""
    # This is a placeholder test that always passes
    assert True


class TestProjectStructure:
    """Test class for project structure validation."""

    def test_project_structure(self) -> None:
        """Test that project has required structure."""
        # Check basic project structure exists
        assert os.path.exists("pyproject.toml"), "pyproject.toml must exist"
        assert os.path.exists("src"), "src directory must exist"

        # Check source module exists
        module_name = "QueenContentAgentv1".replace("-", "_")
        src_path = f"src/{module_name}"
        assert os.path.exists(src_path), f"{src_path} directory must exist"
        assert os.path.exists(f"{src_path}/__init__.py"), "__init__.py must exist"


def test_python_environment() -> None:
    """Test Python environment and dependencies."""
    # Verify Python version
    assert sys.version_info >= (3, 11), "Python 3.11+ required"

    # Test core dependencies are importable
    try:
        import pydantic  # noqa: PLC0415
        from packaging import version  # noqa: PLC0415

        assert version.parse(pydantic.__version__) >= version.parse("2.5.0"), (
            "Pydantic 2.5.0+ required"
        )
    except ImportError:
        pytest.skip("Pydantic not installed - expected for minimal projects")


def test_project_configuration() -> None:
    """Test project configuration is valid."""
    with open("pyproject.toml", "rb") as f:
        config = tomllib.load(f)

    # Verify required project metadata
    assert "project" in config, "Project section required in pyproject.toml"
    assert "name" in config["project"], "Project name required"
    assert "version" in config["project"], "Project version required"
