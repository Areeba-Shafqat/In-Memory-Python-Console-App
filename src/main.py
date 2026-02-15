"""
Entry point for the Todo App.
"""
import sys
import os
# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

try:
    from cli.interface import TodoAppCLI
except ImportError:
    # For when run from root directory
    from .cli.interface import TodoAppCLI


def main():
    """
    Main function to start the Todo App.
    """
    cli = TodoAppCLI()
    cli.start()


if __name__ == "__main__":
    main()