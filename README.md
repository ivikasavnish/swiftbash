# SwiftBash IDE - Enhanced Multi-Pane Bash Editor

A specialized terminal-based IDE for Bash scripting with **three-pane layout**, **real-time variable tracking**, **line-by-line value display**, and **integrated command cheatsheets**.

## 🎯 Key Features

### Three-Pane Layout
1. **Editor Pane (Left)** - Write and edit bash scripts with syntax highlighting
2. **Variables Pane (Right)** - Real-time display of all variables and their values
3. **Output/Cheatsheet Pane (Bottom)** - Command output or interactive cheatsheets

### Line-by-Line Evaluation
- **Ctrl+E**: Evaluate current line with full context
- **Ctrl+B**: Evaluate from start to cursor (block evaluation)
- See results immediately with ✓/✗ indicators
- Inline value display: `→ result` shows what each line produces

### Variable Tracking
- All variables automatically tracked in right pane
- Shows values from evaluated lines up to cursor
- Auto-updates after each evaluation
- Format: `variable_name=value`

### Command Cheatsheets
Built-in cheatsheets for 12 common commands:
- **grep**, **awk**, **sed**, **cut**, **sort**, **find**
- **tar**, **curl**, **git**, **xargs**, **tr**, **wc**

Place cursor on command, press **Ctrl+C** to see examples!

### Syntax Highlighting
- **Cyan**: Keywords (if, for, while, then)
- **Blue**: Builtins (cd, echo, read, export)
- **Magenta**: Commands (grep, awk, sed, cut)
- **Green**: Strings ("text", 'text', `cmd`)
- **Yellow**: Comments and Variables
- **Red**: Errors

## 🚀 Quick Start

### Installation
```bash
cd ~/swiftbash
chmod +x swiftbash bash_ide.py
./test_installation.sh
```

### Basic Usage
```bash
# Start with empty editor
./swiftbash

# Edit existing file
./swiftbash script.sh

# Try demo
./swiftbash examples/demo_enhanced.sh
```

### First Script
```bash
# Type in editor:
name="Alice"          # Press Ctrl+E → see ✓ and →Alice
age=30                # Press Ctrl+E → see ✓ and →30
echo "Hello, $name"   # Press Ctrl+E → see output in bottom pane

# Right pane shows:
# name=Alice
# age=30

# Bottom pane shows:
# Hello, Alice
```

## ⌨️ Keyboard Shortcuts

| Shortcut | Action | Description |
|----------|--------|-------------|
| **Ctrl+E** | Evaluate Line | Test current line with accumulated context |
| **Ctrl+B** | Evaluate Block | Test from start to current line |
| **Ctrl+C** | Cheatsheet | Show/hide cheatsheet for command under cursor |
| **Ctrl+S** | Save | Save file to disk |
| **Ctrl+X** | Exit | Quit editor |
| **Arrow Keys** | Navigate | Move cursor |
| **Enter** | New Line | Insert new line |
| **Backspace** | Delete | Delete character backward |

## 📊 Screen Layout

```
┌─────────────────────────────────┬──────────────────┐
│  EDITOR PANE                    │  VARIABLES PANE  │
│  1  ✓ →Alice                    │  name=Alice      │
│     name="Alice"                │  age=30          │
│  2  ✓ →30                       │  city=NYC        │
│     age=30                      │  3 vars          │
│  3  ✓ →Hello, Alice             │                  │
│     echo "Hello, $name"         │                  │
├─────────────────────────────────┴──────────────────┤
│ STATUS: EDIT | file.sh | 3:15 | [+]                │
├────────────────────────────────────────────────────┤
│ ^E=Eval ^B=Block ^C=Cheat ^S=Save ^X=Exit          │
├────────────────────────────────────────────────────┤
│  OUTPUT/CHEATSHEET PANE                            │
│  Hello, Alice                                      │
│  (or command cheatsheet when Ctrl+C pressed)       │
└────────────────────────────────────────────────────┘
```

## �� Learning Commands

### Interactive Cheatsheets
Place cursor on any command and press **Ctrl+C**:

**Example: grep**
```
1  ✓
   grep "error" /var/log/syslog
   ↑
   cursor here, press Ctrl+C
```

Bottom pane shows:
```
┌─── GREP Cheatsheet ───┐
│ grep pattern file      │
│ grep -i pattern file   │
│ grep -r pattern dir    │
│ grep -v pattern file   │
│ ...                    │
└────────────────────────┘
```

## 📁 Examples

```bash
# Try these examples to learn:
./swiftbash examples/01_variables.sh      # Variable operations
./swiftbash examples/02_conditionals.sh   # If/else logic
./swiftbash examples/03_loops.sh          # For/while loops
./swiftbash examples/04_functions.sh      # Function definitions
./swiftbash examples/05_realworld.sh      # Log analyzer
./swiftbash examples/demo_enhanced.sh     # Full feature demo
```

## 💡 Use Cases

### 1. Rapid Prototyping
Write and test bash commands instantly without saving to file.

### 2. Script Debugging
- Load existing script
- Evaluate line-by-line
- Watch variables in right pane
- See exact output in bottom pane
- Identify issues quickly

### 3. Learning Bash
- Try commands with immediate feedback
- Use built-in cheatsheets
- See variable values change
- Understand control flow visually

### 4. Teaching Tool
- Demonstrate bash concepts live
- Show variable changes in real-time
- Interactive command examples
- Visual feedback for students

## 🔧 Technical Details

### Variable Extraction
- Uses `set -o posix; set` to capture all variables
- Filters out bash internals (BASH*, _, PWD, SHLVL)
- Truncates long values (50 chars max)
- Cleans up quotes from values

### Context Preservation
- Each line evaluation includes all previous lines
- Functions remain defined
- Variables from earlier lines accessible
- Simulates incremental script execution

### Cheatsheet System
- 12 commands with examples
- 4-10 examples per command
- Real-world usage patterns
- Toggle on/off with Ctrl+C

## 📚 Documentation

- **QUICKSTART.md** - 5-minute tutorial
- **REFERENCE.md** - Quick reference card
- **LAYOUT.md** - Detailed pane guide with diagrams
- **ENHANCEMENTS.md** - What's new in enhanced version
- **examples/** - 6 example scripts

## 🛠️ Requirements

- Python 3.6+
- Unix-like OS (Linux, macOS, BSD)
- Bash 4.0+
- Terminal with color support
- Minimum terminal size: 80x24 (recommended: 120x40)

## 📦 Files

```
swiftbash/
├── swiftbash              # CLI wrapper
├── bash_ide.py            # Enhanced multi-pane IDE
├── test_installation.sh   # Installation test
├── README.md              # This file
├── QUICKSTART.md          # 5-minute tutorial
├── REFERENCE.md           # Quick reference
├── LAYOUT.md              # Layout guide
├── ENHANCEMENTS.md        # Enhancement details
└── examples/              # Example scripts
    ├── 01_variables.sh
    ├── 02_conditionals.sh
    ├── 03_loops.sh
    ├── 04_functions.sh
    ├── 05_realworld.sh
    └── demo_enhanced.sh
```

## 🎯 Workflow Examples

### Example 1: Quick Testing
```bash
./swiftbash
# Type: url="https://api.github.com"
# Ctrl+E → see ✓ and →https://api.github.com
# Type: curl -I "$url"
# Ctrl+E → see HTTP headers in bottom pane
```

### Example 2: Debugging
```bash
./swiftbash broken_script.sh
# Move to line 15 (where error happens)
# Press Ctrl+B (evaluate lines 1-15)
# Check variables pane (are values correct?)
# Check output pane (what's the error?)
# Fix line 15
# Press Ctrl+B again
```

### Example 3: Learning
```bash
./swiftbash
# Type: awk '{print $1}' file.txt
# Cursor on 'awk'
# Press Ctrl+C
# Read 8 awk examples
# Try them with Ctrl+E
```

## ⚡ Tips & Tricks

1. **Start Small**: Test one line at a time with Ctrl+E
2. **Build Context**: Earlier lines provide variables for later lines
3. **Use Cheatsheets**: Learn commands interactively with Ctrl+C
4. **Watch Variables**: Right pane shows everything
5. **Check Inline**: `→value` shows immediate results
6. **Save Often**: Ctrl+S to save your work

## 🐛 Troubleshooting

**Q: IDE won't start**
- Check Python: `python3 --version` (need 3.6+)
- Check curses: `python3 -c "import curses"`

**Q: No colors**
- Check terminal: `echo $TERM`
- Try different terminal app

**Q: Cheatsheet not showing**
- Cursor must be ON command name
- Only works for supported commands
- Press Ctrl+C to toggle

**Q: Variables not showing**
- Must evaluate first (Ctrl+E or Ctrl+B)
- Only shows vars from evaluated lines
- Shows vars up to cursor position

## 🔮 Future Enhancements

- [ ] More command cheatsheets (tail, head, uniq, etc.)
- [ ] Variable value editing from right pane
- [ ] History navigation (up/down arrows)
- [ ] Bookmarks for code snippets
- [ ] Export variable values
- [ ] Custom color themes
- [ ] Plugin system

## 📄 License

MIT License - Free for personal and commercial use

## 🙏 Acknowledgments

Built with Python curses for terminal UI
Inspired by need for easier bash debugging
Designed for developers, learners, and teachers

---

**SwiftBash IDE** - Making Bash scripting **visual**, **interactive**, and **easy**! 🎨🚀

Ready to start? Run: `./test_installation.sh` then `./swiftbash examples/demo_enhanced.sh`
