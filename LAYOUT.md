# SwiftBash IDE - Layout Guide

## Three-Pane Layout Visualization

```
┌─────────────────────────────────────────────────────────┬─────────────────────────┐
│ 1    ✓ →Alice                                           │ ┌──── Variables ──────┐ │
│      name="Alice"                                        │ │                      │ │
│                                                          │ │  name=Alice          │ │
│ 2    ✓ →30                                              │ │  age=30              │ │
│      age=30                                              │ │  city=NYC            │ │
│                                                          │ │  score=85            │ │
│ 3    ✓ →NYC                                             │ │  result=Pass         │ │
│      city="NYC"                                          │ │                      │ │
│                                                          │ │  5 vars              │ │
│ 4    ✓                                                   │ └─────────────────────┘ │
│      score=85                                            │                         │
│                                                          │  Variables pane shows:  │
│ 5    ✓ →Pass                                            │  - All defined vars     │
│      result="Pass"                                       │  - Current values       │
│                                                          │  - Auto-updates         │
│ 6    ✓                                                   │  - Scrollable list      │
│      if [ $score -ge 80 ]; then                          │                         │
│                                                          │  Updated after:         │
│ 7    ✓ →Passed!                                         │  - Ctrl+E (eval line)   │
│        echo "Passed!"                                    │  - Ctrl+B (eval block)  │
│                                                          │                         │
│ 8    ✓                                                   │                         │
│      fi                                                  │                         │
│                                                          │                         │
│ 9    Place cursor here and press Ctrl+C                 │                         │
│      grep "pattern" file                                 │                         │
│                                                          │                         │
│ Legend:                                                  │                         │
│ ✓ = Success     ✗ = Failed    → = Inline result        │                         │
│ Cyan=Keywords   Blue=Builtins  Magenta=Commands         │                         │
├─────────────────────────────────────────────────────────┴─────────────────────────┤
│ ──────────────────────────────────────────────────────────────────────────────── │
├──────────────────────────────────────────────────────────────────────────────────┤
│  EDIT   myscript.sh                                                    9:30  [+]  │
├──────────────────────────────────────────────────────────────────────────────────┤
│ ^E=Eval-Line  ^B=Eval-Block  ^C=Cheatsheet  ^S=Save  ^X=Exit                     │
├──────────────────────────────────────────────────────────────────────────────────┤
│ ┌─────────── GREP Cheatsheet (Ctrl+C to close) ──────────┐                       │
│ │                                                          │                       │
│ │  grep pattern file      # Search for pattern            │                       │
│ │  grep -i pattern file   # Case insensitive              │                       │
│ │  grep -r pattern dir    # Recursive search              │                       │
│ │  grep -v pattern file   # Invert match                  │                       │
│ │  grep -n pattern file   # Show line numbers             │                       │
│ │  grep -c pattern file   # Count matches                 │                       │
│ │  grep -l pattern files  # List matching files           │                       │
│ │  grep -E "p1|p2" file   # Extended regex (OR)           │                       │
│ │                                                          │                       │
│ └──────────────────────────────────────────────────────────┘                       │
└──────────────────────────────────────────────────────────────────────────────────┘

     ▲                                                                  ▲
     │                                                                  │
  Editor Pane                                                    Variable Pane
  - Write code here                                              - See all variables
  - Line numbers                                                 - Real-time updates
  - Eval indicators                                              - Values at cursor
  - Inline values                                                - Scrollable
  - Syntax colors
  
                            ▼
                   Bottom Pane (Dual Purpose)
                   - Shows OUTPUT when evaluating
                   - Shows CHEATSHEET when Ctrl+C on command
```

## Pane Details

### 1. Editor Pane (Main Area - Left/Center)

**What you see:**
- Line numbers (1, 2, 3...)
- Eval indicators: ✓ (success) or ✗ (failed)
- Inline values: → followed by result
- Your bash code with syntax highlighting

**Color coding:**
- **Cyan**: Keywords (if, for, while, then, do, done)
- **Blue**: Builtins (cd, echo, read, export, declare)
- **Magenta**: Commands (grep, awk, sed, cut, sort)
- **Green**: Strings ("text", 'text', `cmd`)
- **Yellow**: Comments (#...) and Variables ($var)
- **Red**: Errors in output
- **White**: Normal text

**Indicators:**
```
Line#  Eval  Value     Code
  1     ✓   →Alice    name="Alice"
  2     ✗            bad command here
  3                  # Not evaluated yet
```

### 2. Variables Pane (Right Side)

**What you see:**
```
┌─── Variables ────┐
│ name=Alice       │
│ age=30           │
│ city=NYC         │
│ count=5          │
│                  │
│ 4 vars           │
└──────────────────┘
```

**Features:**
- Shows variables from ALL evaluated lines
- Only shows vars up to current cursor position
- Auto-updates after Ctrl+E or Ctrl+B
- Truncates long values (max 50 chars)
- Scrollable with many variables
- Count shown at bottom

**Variable types shown:**
- Simple variables: `x=10`
- Strings: `name=Alice`
- Arrays: `arr=(a b c)` shown as `arr=(a b c)`
- Command results: `result=Hello`

### 3. Bottom Pane (Dual Purpose)

**Mode A: Output Display** (default)
```
┌─── Output ───────────────────────┐
│ Hello, Alice                      │
│ Age: 30                           │
│ City: NYC                         │
│ Process complete!                 │
└───────────────────────────────────┘
```

Shows:
- stdout from evaluated line
- stderr if command failed
- Multiple lines supported
- Scrollable for long output
- Color: Green for success, Red for errors

**Mode B: Cheatsheet Display** (Ctrl+C on command)
```
┌─── GREP Cheatsheet (Ctrl+C to close) ───┐
│ grep pattern file      # Search          │
│ grep -i pattern file   # Case ignore     │
│ grep -r pattern dir    # Recursive       │
│ ...                                       │
└──────────────────────────────────────────┘
```

Shows:
- Usage examples for command
- Common options and flags
- Real-world patterns
- One example per line
- Toggle with Ctrl+C

## Status Bar

```
 EDIT   myscript.sh                     9:30  [+]
 └┬─┘   └────┬─────┘                    └┬┘   └┬┘
  │          │                           │     │
  │          │                           │     Modified indicator
  │          │                           Position (line:col)
  │          Filename
  Current mode (EDIT/EVAL)
```

## Help Bar

```
^E=Eval-Line  ^B=Eval-Block  ^C=Cheatsheet  ^S=Save  ^X=Exit
```
Always visible, shows available keyboard shortcuts.

## Interaction Flow

### Flow 1: Evaluate Line
```
1. Type code in editor
2. Press Ctrl+E
3. See ✓ indicator
4. See → value inline
5. Check variables pane (updated)
6. Check output pane (result)
```

### Flow 2: Use Cheatsheet
```
1. Type command (grep, awk, etc.)
2. Place cursor on command name
3. Press Ctrl+C
4. Read examples in bottom pane
5. Try example with Ctrl+E
6. Press Ctrl+C again to hide
```

### Flow 3: Debug Script
```
1. Load file: ./swiftbash script.sh
2. Move to problem line
3. Press Ctrl+B (eval up to here)
4. Check variables pane (are they correct?)
5. Check output pane (what's the error?)
6. Fix and re-evaluate
```

## Pane Sizing

Panes automatically adjust to terminal size:

**Minimum:** 80x24
- Editor: ~45 columns
- Variables: ~30 columns  
- Bottom: ~8 rows

**Recommended:** 120x40
- Editor: ~85 columns
- Variables: ~35 columns
- Bottom: ~10 rows

**Large terminal:** 160x50
- More space for all panes
- Longer lines visible
- More output visible

## Tips for Each Pane

### Editor Pane Tips
1. Watch for ✓/✗ as you evaluate
2. Inline values show last output
3. Use syntax colors to spot errors
4. Scroll with arrow keys

### Variables Pane Tips
1. Check after each evaluation
2. Verify variable values are correct
3. Use for debugging wrong values
4. Great for teaching/demos

### Bottom Pane Tips
1. Read full output here
2. Toggle cheatsheet with Ctrl+C
3. Learn command syntax interactively
4. Scrollable for long output

---

**The three panes work together to give you:**
- Visual feedback (editor indicators)
- State inspection (variable values)
- Results and help (output/cheatsheet)

This makes bash scripting **visual**, **interactive**, and **easier to learn**! 🎯
