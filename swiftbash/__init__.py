"""
SwiftBash IDE - A visual, interactive Bash development environment

Features:
- Three-pane layout (editor, variables, output/cheatsheet)
- Line-by-line evaluation with context preservation
- Real-time variable tracking
- Built-in command cheatsheets
- Syntax highlighting
"""

__version__ = "1.0.0"
__author__ = "SwiftBash Contributors"

from .bash_ide import cli_main as main

__all__ = ['main']
