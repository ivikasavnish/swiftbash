#!/bin/bash
# Test script for SwiftBash IDE
# This validates the installation and basic functionality

echo "==================================="
echo "SwiftBash IDE - Installation Test"
echo "==================================="
echo ""

# Test 1: Check Python
echo "[1/6] Checking Python..."
if command -v python3 &> /dev/null; then
    version=$(python3 --version 2>&1)
    echo "✓ Python found: $version"
else
    echo "✗ Python 3 not found"
    exit 1
fi

# Test 2: Check curses module
echo "[2/6] Checking curses module..."
if python3 -c "import curses" 2>/dev/null; then
    echo "✓ Curses module available"
else
    echo "✗ Curses module not available"
    exit 1
fi

# Test 3: Check bash_ide.py exists
echo "[3/6] Checking bash_ide.py..."
if [ -f "bash_ide.py" ]; then
    echo "✓ bash_ide.py found"
else
    echo "✗ bash_ide.py not found"
    exit 1
fi

# Test 4: Check swiftbash wrapper exists
echo "[4/6] Checking swiftbash wrapper..."
if [ -f "swiftbash" ]; then
    echo "✓ swiftbash wrapper found"
else
    echo "✗ swiftbash wrapper not found"
    exit 1
fi

# Test 5: Check executable permissions
echo "[5/6] Checking permissions..."
if [ -x "bash_ide.py" ] && [ -x "swiftbash" ]; then
    echo "✓ Files are executable"
else
    echo "! Files not executable, fixing..."
    chmod +x bash_ide.py swiftbash
    echo "✓ Permissions fixed"
fi

# Test 6: Check examples directory
echo "[6/6] Checking examples..."
if [ -d "examples" ]; then
    count=$(ls examples/*.sh 2>/dev/null | wc -l)
    echo "✓ Examples directory found ($count examples)"
else
    echo "! Examples directory not found (optional)"
fi

echo ""
echo "==================================="
echo "Installation Test: PASSED ✓"
echo "==================================="
echo ""
echo "Next steps:"
echo "  1. Run: ./swiftbash"
echo "  2. Or try an example: ./swiftbash examples/01_variables.sh"
echo "  3. Read QUICKSTART.md for a 5-minute tutorial"
echo ""
echo "Keyboard shortcuts:"
echo "  Ctrl+E = Evaluate line"
echo "  Ctrl+B = Evaluate block"
echo "  Ctrl+H = Get help"
echo "  Ctrl+S = Save"
echo "  Ctrl+X = Exit"
echo ""
