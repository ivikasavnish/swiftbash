#!/usr/bin/env python3
"""
SwiftBash IDE Enhanced - Multi-pane editor with variable display and cheatsheet
Features:
- Three-pane layout: Editor (left), Variables (right), Output/Cheatsheet (bottom)
- Line-by-line value display
- Command cheatsheets for grep, awk, sed, cut, etc.
- Real-time variable tracking
"""

import curses
import subprocess
import os
import re
import tempfile
from typing import List, Tuple, Dict, Optional
from dataclasses import dataclass, field

@dataclass
class CommandCheatsheet:
    """Cheatsheet for common commands"""
    
    CHEATSHEETS = {
        'grep': [
            'grep pattern file      # Search for pattern',
            'grep -i pattern file   # Case insensitive',
            'grep -r pattern dir    # Recursive search',
            'grep -v pattern file   # Invert match',
            'grep -n pattern file   # Show line numbers',
            'grep -c pattern file   # Count matches',
            'grep -l pattern files  # List matching files',
            'grep -E "p1|p2" file   # Extended regex (OR)',
            'grep -A 2 pattern file # 2 lines After match',
            'grep -B 2 pattern file # 2 lines Before match',
        ],
        'awk': [
            'awk \'{print $1}\' file        # Print first column',
            'awk \'{print $1,$3}\' file     # Print columns 1,3',
            'awk \'/pattern/ {print}\' file # Filter by pattern',
            'awk \'{sum+=$1} END {print sum}\' # Sum column',
            'awk \'NR>1 {print}\' file      # Skip first line',
            'awk -F: \'{print $1}\' file    # Custom delimiter',
            'awk \'{print NF}\' file        # Number of fields',
            'awk \'$3>100 {print}\' file    # Conditional print',
        ],
        'sed': [
            'sed "s/old/new/" file         # Replace first occurrence',
            'sed "s/old/new/g" file        # Replace all occurrences',
            'sed "s/old/new/i" file        # Case insensitive',
            'sed "2d" file                 # Delete line 2',
            'sed "1,3d" file               # Delete lines 1-3',
            'sed -n "5p" file              # Print only line 5',
            'sed "/pattern/d" file         # Delete matching lines',
            'sed "s/^/prefix/" file        # Add prefix to lines',
        ],
        'cut': [
            'cut -d: -f1 file       # Field 1, delimiter :',
            'cut -d: -f1,3 file     # Fields 1 and 3',
            'cut -d: -f1-3 file     # Fields 1 to 3',
            'cut -c1-5 file         # Characters 1 to 5',
            'cut -f2 --complement   # All except field 2',
        ],
        'sort': [
            'sort file              # Sort alphabetically',
            'sort -r file           # Reverse sort',
            'sort -n file           # Numeric sort',
            'sort -k2 file          # Sort by 2nd column',
            'sort -u file           # Sort and unique',
            'sort -t: -k3 file      # Custom delimiter, 3rd field',
        ],
        'find': [
            'find . -name "*.sh"    # Find by name',
            'find . -type f         # Find files only',
            'find . -type d         # Find directories only',
            'find . -mtime -7       # Modified in last 7 days',
            'find . -size +1M       # Larger than 1MB',
            'find . -name "*.log" -delete # Find and delete',
            'find . -name "*.sh" -exec chmod +x {} \\;',
        ],
        'tar': [
            'tar -czf arch.tar.gz dir/  # Create gzip archive',
            'tar -xzf arch.tar.gz       # Extract gzip archive',
            'tar -tzf arch.tar.gz       # List archive contents',
            'tar -xzf arch.tar.gz file  # Extract specific file',
            'tar -czf - dir/ | ssh host "tar -xzf -" # Remote',
        ],
        'curl': [
            'curl http://example.com         # GET request',
            'curl -o file.html http://...    # Save to file',
            'curl -I http://example.com      # Headers only',
            'curl -X POST -d "data" http://  # POST request',
            'curl -H "Auth: token" http://   # Custom header',
            'curl -L http://example.com      # Follow redirects',
        ],
        'git': [
            'git status                 # Show status',
            'git add file               # Stage file',
            'git commit -m "msg"        # Commit',
            'git push origin main       # Push to remote',
            'git pull                   # Pull changes',
            'git log --oneline -10      # Last 10 commits',
            'git diff                   # Show changes',
            'git checkout -b branch     # New branch',
        ],
        'xargs': [
            'find . -name "*.txt" | xargs grep "pattern"',
            'ls | xargs -I {} echo "File: {}"',
            'echo "1 2 3" | xargs -n1    # One arg per line',
            'find . -type f | xargs -P4 process # Parallel',
        ],
        'tr': [
            'tr "a-z" "A-Z"         # Lowercase to uppercase',
            'tr -d "aeiou"          # Delete vowels',
            'tr -s " "              # Squeeze spaces',
            'tr "\\n" " "           # Replace newlines with spaces',
        ],
        'wc': [
            'wc -l file             # Count lines',
            'wc -w file             # Count words',
            'wc -c file             # Count bytes',
            'wc -m file             # Count characters',
        ],
    }
    
    @classmethod
    def get_cheatsheet(cls, command: str) -> List[str]:
        """Get cheatsheet for a command"""
        return cls.CHEATSHEETS.get(command, [f'No cheatsheet for: {command}'])
    
    @classmethod
    def has_cheatsheet(cls, command: str) -> bool:
        """Check if command has a cheatsheet"""
        return command in cls.CHEATSHEETS

@dataclass
class BashKeywords:
    """Comprehensive Bash language definitions"""
    keywords = {
        'if', 'then', 'else', 'elif', 'fi', 'case', 'esac', 'for', 'select',
        'while', 'until', 'do', 'done', 'in', 'function', 'time', 'coproc',
        'declare', 'typeset', 'local', 'readonly', 'export', 'return',
        'break', 'continue', 'exit', 'source', 'eval', 'exec', 'trap',
        'shift', 'unset', 'let', 'read', 'echo', 'printf', 'test', 'true', 'false'
    }
    
    builtins = {
        'alias', 'bg', 'bind', 'builtin', 'caller', 'cd', 'command', 'compgen',
        'complete', 'compopt', 'dirs', 'disown', 'enable', 'fc', 'fg', 'getopts',
        'hash', 'help', 'history', 'jobs', 'kill', 'logout', 'mapfile', 'popd',
        'pushd', 'pwd', 'readarray', 'shopt', 'suspend', 'type', 'ulimit',
        'umask', 'unalias', 'wait', 'set'
    }
    
    common_commands = {
        'ls', 'grep', 'awk', 'sed', 'cat', 'cut', 'sort', 'uniq', 'head', 'tail',
        'find', 'xargs', 'wc', 'tr', 'tee', 'paste', 'join', 'diff', 'patch',
        'mkdir', 'rmdir', 'rm', 'cp', 'mv', 'touch', 'chmod', 'chown', 'ln',
        'tar', 'gzip', 'gunzip', 'zip', 'unzip', 'curl', 'wget', 'ssh', 'scp',
        'rsync', 'git', 'docker', 'npm', 'pip', 'make', 'gcc', 'python', 'node'
    }

@dataclass
class EvalResult:
    """Result of evaluating a line or block"""
    success: bool
    output: str
    error: str
    exit_code: int
    variables: Dict[str, str] = field(default_factory=dict)
    line_value: str = ""

class BashContext:
    """Maintains Bash execution context for line-by-line evaluation"""
    
    def __init__(self):
        self.variables: Dict[str, str] = {}
        self.functions: Dict[str, str] = {}
        self.history: List[str] = []
        self.tracked_vars: set = set()  # Track variables we've seen
        
    def evaluate_line(self, line: str, accumulated_context: str = "") -> EvalResult:
        """Evaluate a single line with accumulated context"""
        if not line.strip() or line.strip().startswith('#'):
            return EvalResult(True, "", "", 0)
        
        # Extract variable names from current line and context
        new_vars = self._extract_var_names_from_line(line)
        all_context_vars = self._extract_var_names_from_line(accumulated_context)
        self.tracked_vars.update(new_vars)
        self.tracked_vars.update(all_context_vars)
        
        # Build script that exports only tracked variables
        script = accumulated_context + "\n" + line + "\n"
        script += 'echo "<<<VARS_START>>>"\n'
        
        # Only dump variables we're tracking  
        for var in sorted(self.tracked_vars):
            # Use eval to safely print variable if it exists
            script += f'[ -n "${{!{var}@}}" ] && echo "{var}=${{{var}}}" 2>/dev/null || true\n'
        
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
                f.write(script)
                temp_file = f.name
            
            result = subprocess.run(
                ['bash', temp_file],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            os.unlink(temp_file)
            
            # Extract variables and output
            variables, clean_output = self._parse_output(result.stdout, result.stderr)
            
            # Get line value (last meaningful output before VARS_START)
            line_value = ""
            if clean_output.strip():
                lines = clean_output.strip().split('\n')
                line_value = lines[-1] if lines else ""
            
            return EvalResult(
                success=result.returncode == 0,
                output=clean_output,
                error=result.stderr.strip(),
                exit_code=result.returncode,
                variables=variables,
                line_value=line_value[:40]
            )
        except subprocess.TimeoutExpired:
            return EvalResult(False, "", "Execution timeout", -1)
        except Exception as e:
            return EvalResult(False, "", str(e), -1)
    
    def _extract_var_names_from_line(self, line: str) -> set:
        """Extract variable names from bash code"""
        vars_found = set()
        # Match variable assignments: var=value
        for match in re.finditer(r'\b([a-zA-Z_][a-zA-Z0-9_]*)\s*=', line):
            vars_found.add(match.group(1))
        # Match declare/local/export statements
        for match in re.finditer(r'(?:declare|local|export|readonly)\s+(?:-\w+\s+)?([a-zA-Z_][a-zA-Z0-9_]*)', line):
            vars_found.add(match.group(1))
        return vars_found
    
    def _parse_output(self, stdout: str, stderr: str) -> Tuple[Dict[str, str], str]:
        """Parse output to extract variables and clean output"""
        variables = {}
        clean_lines = []
        in_var_section = False
        
        for line in stdout.split('\n'):
            # Check for variable section marker
            if '<<<VARS_START>>>' in line:
                in_var_section = True
                continue
            
            if in_var_section:
                # Parse variable line: var_name=value
                if '=' in line and line.strip():
                    match = re.match(r'^([a-zA-Z_][a-zA-Z0-9_]*)=(.*)', line)
                    if match:
                        var_name = match.group(1)
                        var_value = match.group(2)
                        # Truncate long values
                        variables[var_name] = var_value[:50]
            else:
                # Regular output (before variable section)
                if line.strip():
                    clean_lines.append(line)
        
        clean_output = '\n'.join(clean_lines)
        return variables, clean_output

class BashEditor:
    """Main editor class with multi-pane layout"""
    
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.lines: List[str] = [""]
        self.cursor_y = 0
        self.cursor_x = 0
        self.scroll_offset = 0
        self.mode = "EDIT"
        self.context = BashContext()
        self.eval_results: Dict[int, EvalResult] = {}
        self.keywords = BashKeywords()
        self.filename = None
        self.modified = False
        self.show_cheatsheet = False
        self.current_cheat_command = None
        self.var_scroll_offset = 0
        self.cheat_scroll_offset = 0
        
        # Initialize colors
        curses.start_color()
        curses.use_default_colors()
        curses.init_pair(1, curses.COLOR_CYAN, -1)
        curses.init_pair(2, curses.COLOR_GREEN, -1)
        curses.init_pair(3, curses.COLOR_YELLOW, -1)
        curses.init_pair(4, curses.COLOR_RED, -1)
        curses.init_pair(5, curses.COLOR_MAGENTA, -1)
        curses.init_pair(6, curses.COLOR_BLUE, -1)
        curses.init_pair(7, curses.COLOR_WHITE, -1)
        curses.init_pair(8, curses.COLOR_BLACK, curses.COLOR_CYAN)
        curses.init_pair(9, curses.COLOR_GREEN, -1)
        curses.init_pair(10, curses.COLOR_YELLOW, -1)
        curses.init_pair(11, curses.COLOR_BLACK, curses.COLOR_WHITE)
        
        curses.curs_set(1)
        self.stdscr.keypad(True)
    
    def get_all_variables(self) -> Dict[str, str]:
        """Get all variables from evaluated lines up to cursor"""
        all_vars = {}
        for line_num in sorted(self.eval_results.keys()):
            if line_num <= self.cursor_y:
                result = self.eval_results[line_num]
                all_vars.update(result.variables)
        return all_vars
    
    def highlight_line(self, line: str, y: int, x_start: int, max_width: int):
        """Render line with syntax highlighting and value display"""
        max_y, max_x = self.stdscr.getmaxyx()
        if y >= max_y:
            return
        
        # Line number
        line_num = f"{y + self.scroll_offset + 1:4} "
        try:
            self.stdscr.addstr(y, x_start, line_num, curses.color_pair(6))
        except:
            return
        
        # Eval indicator
        eval_char = " "
        if y + self.scroll_offset in self.eval_results:
            result = self.eval_results[y + self.scroll_offset]
            eval_char = "✓" if result.success else "✗"
            color = curses.color_pair(9) if result.success else curses.color_pair(4)
            try:
                self.stdscr.addstr(y, x_start + 5, eval_char, color)
            except:
                pass
        
        # Line value display (inline)
        value_offset = 7
        if y + self.scroll_offset in self.eval_results:
            result = self.eval_results[y + self.scroll_offset]
            if result.line_value:
                value_display = f"→{result.line_value[:12]}"
                try:
                    self.stdscr.addstr(y, x_start + value_offset, 
                                     value_display, curses.color_pair(3))
                    value_offset += len(value_display) + 1
                except:
                    pass
        
        # Code starts here
        x_offset = x_start + 22
        x = 0
        in_string = False
        string_char = None
        
        while x < len(line) and x_offset + x < x_start + max_width - 1:
            char = line[x]
            
            # Comments
            if char == '#' and not in_string:
                remaining = line[x:min(len(line), x_start + max_width - x_offset - 1)]
                try:
                    self.stdscr.addstr(y, x_offset + x, remaining, curses.color_pair(3))
                except:
                    pass
                break
            
            # Strings
            if char in ('"', "'", '`') and (x == 0 or line[x-1] != '\\'):
                if not in_string:
                    in_string = True
                    string_char = char
                elif char == string_char:
                    in_string = False
                    string_char = None
                try:
                    self.stdscr.addstr(y, x_offset + x, char, curses.color_pair(2))
                except:
                    pass
                x += 1
                continue
            
            if in_string:
                try:
                    self.stdscr.addstr(y, x_offset + x, char, curses.color_pair(2))
                except:
                    pass
                x += 1
                continue
            
            # Keywords and commands
            if char.isalpha() or char == '_':
                word_start = x
                while x < len(line) and (line[x].isalnum() or line[x] in ('_', '-')):
                    x += 1
                word = line[word_start:x]
                
                if word in self.keywords.keywords:
                    color = curses.color_pair(1)
                elif word in self.keywords.builtins:
                    color = curses.color_pair(6)
                elif word in self.keywords.common_commands:
                    color = curses.color_pair(5)
                else:
                    color = curses.color_pair(7)
                
                try:
                    self.stdscr.addstr(y, x_offset + word_start, word, color)
                except:
                    pass
                continue
            
            # Variables
            if char == '$':
                var_start = x
                x += 1
                if x < len(line) and line[x] == '{':
                    while x < len(line) and line[x] != '}':
                        x += 1
                    x += 1
                else:
                    while x < len(line) and (line[x].isalnum() or line[x] == '_'):
                        x += 1
                try:
                    self.stdscr.addstr(y, x_offset + var_start, line[var_start:x], 
                                     curses.color_pair(10))
                except:
                    pass
                continue
            
            # Default
            try:
                self.stdscr.addstr(y, x_offset + x, char, curses.color_pair(7))
            except:
                pass
            x += 1
    
    def draw_variable_pane(self, x_start: int, y_start: int, width: int, height: int):
        """Draw right pane with variables"""
        # Title bar
        title = " Variables "
        try:
            self.stdscr.attron(curses.color_pair(11))
            self.stdscr.addstr(y_start, x_start, " " * width)
            self.stdscr.addstr(y_start, x_start + (width - len(title)) // 2, title)
            self.stdscr.attroff(curses.color_pair(11))
        except:
            pass
        
        # Get variables
        variables = self.get_all_variables()
        
        # Draw variables
        y = y_start + 1
        var_list = sorted(variables.items())
        
        for i, (name, value) in enumerate(var_list):
            if i < self.var_scroll_offset:
                continue
            if y >= y_start + height:
                break
            
            var_line = f"{name}={value}"
            if len(var_line) > width - 2:
                var_line = var_line[:width-5] + "..."
            
            try:
                self.stdscr.addstr(y, x_start + 1, var_line[:width-2], 
                                 curses.color_pair(10))
            except:
                pass
            y += 1
        
        # Show count
        if variables:
            count_text = f" {len(variables)} vars "
            try:
                self.stdscr.addstr(y_start + height - 1, x_start + 1, 
                                 count_text, curses.color_pair(6))
            except:
                pass
    
    def draw_bottom_pane(self, y_start: int, width: int, height: int):
        """Draw bottom pane with cheatsheet or results"""
        # Title bar
        if self.show_cheatsheet and self.current_cheat_command:
            title = f" {self.current_cheat_command.upper()} Cheatsheet (Ctrl+C to close) "
        else:
            title = " Output (Place cursor on grep/awk/sed/cut and press Ctrl+C for cheatsheet) "
        
        try:
            self.stdscr.attron(curses.color_pair(11))
            self.stdscr.addstr(y_start, 0, " " * width)
            title_x = max(0, (width - len(title)) // 2)
            self.stdscr.addstr(y_start, title_x, title[:width])
            self.stdscr.attroff(curses.color_pair(11))
        except:
            pass
        
        y = y_start + 1
        
        if self.show_cheatsheet and self.current_cheat_command:
            # Show cheatsheet
            cheat_lines = CommandCheatsheet.get_cheatsheet(self.current_cheat_command)
            for i, line in enumerate(cheat_lines):
                if i < self.cheat_scroll_offset:
                    continue
                if y >= y_start + height:
                    break
                try:
                    self.stdscr.addstr(y, 1, line[:width-2], curses.color_pair(2))
                except:
                    pass
                y += 1
        else:
            # Show output for current line
            if self.cursor_y in self.eval_results:
                result = self.eval_results[self.cursor_y]
                
                # Show output
                if result.output:
                    lines = result.output.split('\n')
                    for line in lines[:height-2]:
                        if y >= y_start + height:
                            break
                        try:
                            color = curses.color_pair(9) if result.success else curses.color_pair(4)
                            self.stdscr.addstr(y, 1, line[:width-2], color)
                        except:
                            pass
                        y += 1
                
                # Show error
                if result.error and not result.output:
                    lines = result.error.split('\n')
                    for line in lines[:height-2]:
                        if y >= y_start + height:
                            break
                        try:
                            self.stdscr.addstr(y, 1, line[:width-2], curses.color_pair(4))
                        except:
                            pass
                        y += 1
    
    def draw_screen(self):
        """Draw the entire screen with three panes"""
        self.stdscr.clear()
        max_y, max_x = self.stdscr.getmaxyx()
        
        # Calculate pane sizes
        var_pane_width = min(35, max_x // 4)
        bottom_pane_height = min(10, max_y // 3)
        editor_width = max_x - var_pane_width - 1
        editor_height = max_y - bottom_pane_height - 3
        
        # Draw editor pane (left)
        visible_lines = editor_height
        for i in range(visible_lines):
            line_idx = i + self.scroll_offset
            if line_idx < len(self.lines):
                self.highlight_line(self.lines[line_idx], i, 0, editor_width)
        
        # Draw vertical separator
        for y in range(editor_height):
            try:
                self.stdscr.addstr(y, editor_width, "│", curses.color_pair(7))
            except:
                pass
        
        # Draw variable pane (right)
        self.draw_variable_pane(editor_width + 1, 0, var_pane_width - 1, editor_height)
        
        # Draw horizontal separator
        try:
            self.stdscr.addstr(editor_height, 0, "─" * max_x, curses.color_pair(7))
        except:
            pass
        
        # Status bar
        status_y = editor_height + 1
        mode_text = f" {self.mode} "
        file_text = f" {self.filename or 'untitled'} "
        modified_text = " [+] " if self.modified else " "
        pos_text = f" {self.cursor_y + 1}:{self.cursor_x + 1} "
        
        try:
            self.stdscr.addstr(status_y, 0, " " * max_x, curses.color_pair(8))
            self.stdscr.addstr(status_y, 0, mode_text, curses.color_pair(8) | curses.A_BOLD)
            self.stdscr.addstr(status_y, len(mode_text), file_text, curses.color_pair(8))
            self.stdscr.addstr(status_y, max_x - len(pos_text) - len(modified_text), 
                              modified_text, curses.color_pair(8))
            self.stdscr.addstr(status_y, max_x - len(pos_text), pos_text, curses.color_pair(8))
        except:
            pass
        
        # Help bar
        help_y = editor_height + 2
        help_text = "^E=Eval-Line ^B=Eval-Block ^C=Cheatsheet ^S=Save ^X=Exit"
        try:
            self.stdscr.addstr(help_y, 0, help_text[:max_x-1], curses.color_pair(7))
        except:
            pass
        
        # Draw bottom pane (output/cheatsheet)
        self.draw_bottom_pane(editor_height + 3, max_x, bottom_pane_height)
        
        # Position cursor
        screen_y = self.cursor_y - self.scroll_offset
        if 0 <= screen_y < visible_lines:
            try:
                self.stdscr.move(screen_y, 22 + min(self.cursor_x, editor_width - 23))
            except:
                pass
        
        self.stdscr.refresh()
    
    def get_current_word(self) -> str:
        """Get word under cursor"""
        line = self.lines[self.cursor_y]
        if self.cursor_x >= len(line):
            # Look backwards
            if len(line) > 0:
                pos = len(line) - 1
            else:
                return ""
        else:
            pos = self.cursor_x
        
        start = pos
        while start > 0 and (line[start-1].isalnum() or line[start-1] in ('_', '-')):
            start -= 1
        
        end = pos
        while end < len(line) and (line[end].isalnum() or line[end] in ('_', '-')):
            end += 1
        
        return line[start:end]
    
    def toggle_cheatsheet(self):
        """Toggle cheatsheet for current command"""
        word = self.get_current_word()
        if CommandCheatsheet.has_cheatsheet(word):
            if self.show_cheatsheet and self.current_cheat_command == word:
                self.show_cheatsheet = False
                self.current_cheat_command = None
            else:
                self.show_cheatsheet = True
                self.current_cheat_command = word
                self.cheat_scroll_offset = 0
        else:
            self.show_cheatsheet = False
            self.current_cheat_command = None
    
    def evaluate_line(self, line_num: int):
        """Evaluate a single line"""
        if line_num >= len(self.lines):
            return
        
        context = "\n".join(self.lines[:line_num])
        line = self.lines[line_num]
        
        result = self.context.evaluate_line(line, context)
        self.eval_results[line_num] = result
        self.mode = "EVAL"
    
    def evaluate_block(self):
        """Evaluate from start to current line"""
        for i in range(self.cursor_y + 1):
            self.evaluate_line(i)
        self.mode = "EVAL"
    
    def save_file(self):
        """Save file"""
        if not self.filename:
            self.filename = self.prompt("Save as: ")
            if not self.filename:
                return
        
        try:
            with open(self.filename, 'w') as f:
                f.write("\n".join(self.lines))
            self.modified = False
            self.show_message(f"Saved to {self.filename}")
        except Exception as e:
            self.show_message(f"Error: {str(e)}", error=True)
    
    def load_file(self, filename: str):
        """Load file"""
        try:
            with open(filename, 'r') as f:
                self.lines = f.read().split('\n')
            self.filename = filename
            self.modified = False
            self.cursor_y = 0
            self.cursor_x = 0
        except Exception as e:
            self.lines = [""]
            self.show_message(f"Error loading: {str(e)}", error=True)
    
    def prompt(self, message: str) -> str:
        """Show input prompt"""
        max_y, max_x = self.stdscr.getmaxyx()
        try:
            self.stdscr.addstr(max_y - 1, 0, " " * max_x)
            self.stdscr.addstr(max_y - 1, 0, message)
        except:
            pass
        curses.echo()
        curses.curs_set(1)
        try:
            result = self.stdscr.getstr(max_y - 1, len(message)).decode('utf-8')
        except:
            result = ""
        curses.noecho()
        return result
    
    def show_message(self, message: str, error: bool = False):
        """Show message"""
        max_y, max_x = self.stdscr.getmaxyx()
        color = curses.color_pair(4) if error else curses.color_pair(9)
        try:
            self.stdscr.addstr(max_y - 1, 0, " " * max_x)
            self.stdscr.addstr(max_y - 1, 0, message[:max_x-1], color)
            self.stdscr.refresh()
            curses.napms(1500)
        except:
            pass
    
    def handle_key(self, key):
        """Handle keyboard input"""
        max_y, max_x = self.stdscr.getmaxyx()
        visible_lines = max_y - 13
        
        if key == 24:  # Ctrl+X
            return False
        elif key == 19:  # Ctrl+S
            self.save_file()
            return True
        elif key == 5:  # Ctrl+E
            self.evaluate_line(self.cursor_y)
            return True
        elif key == 2:  # Ctrl+B
            self.evaluate_block()
            return True
        elif key == 3:  # Ctrl+C
            self.toggle_cheatsheet()
            return True
        
        elif key == curses.KEY_UP:
            if self.cursor_y > 0:
                self.cursor_y -= 1
                self.cursor_x = min(self.cursor_x, len(self.lines[self.cursor_y]))
                if self.cursor_y < self.scroll_offset:
                    self.scroll_offset = self.cursor_y
            self.mode = "EDIT"
        elif key == curses.KEY_DOWN:
            if self.cursor_y < len(self.lines) - 1:
                self.cursor_y += 1
                self.cursor_x = min(self.cursor_x, len(self.lines[self.cursor_y]))
                if self.cursor_y >= self.scroll_offset + visible_lines:
                    self.scroll_offset = self.cursor_y - visible_lines + 1
            self.mode = "EDIT"
        elif key == curses.KEY_LEFT:
            if self.cursor_x > 0:
                self.cursor_x -= 1
            elif self.cursor_y > 0:
                self.cursor_y -= 1
                self.cursor_x = len(self.lines[self.cursor_y])
        elif key == curses.KEY_RIGHT:
            if self.cursor_x < len(self.lines[self.cursor_y]):
                self.cursor_x += 1
            elif self.cursor_y < len(self.lines) - 1:
                self.cursor_y += 1
                self.cursor_x = 0
        
        elif key == 10 or key == curses.KEY_ENTER:
            line = self.lines[self.cursor_y]
            self.lines[self.cursor_y] = line[:self.cursor_x]
            self.lines.insert(self.cursor_y + 1, line[self.cursor_x:])
            self.cursor_y += 1
            self.cursor_x = 0
            self.modified = True
        elif key == curses.KEY_BACKSPACE or key == 127:
            if self.cursor_x > 0:
                line = self.lines[self.cursor_y]
                self.lines[self.cursor_y] = line[:self.cursor_x-1] + line[self.cursor_x:]
                self.cursor_x -= 1
                self.modified = True
            elif self.cursor_y > 0:
                line = self.lines.pop(self.cursor_y)
                self.cursor_y -= 1
                self.cursor_x = len(self.lines[self.cursor_y])
                self.lines[self.cursor_y] += line
                self.modified = True
        elif 32 <= key <= 126:
            char = chr(key)
            line = self.lines[self.cursor_y]
            self.lines[self.cursor_y] = line[:self.cursor_x] + char + line[self.cursor_x:]
            self.cursor_x += 1
            self.modified = True
        
        return True
    
    def run(self):
        """Main editor loop"""
        self.draw_screen()
        
        while True:
            try:
                key = self.stdscr.getch()
                if not self.handle_key(key):
                    break
                self.draw_screen()
            except KeyboardInterrupt:
                break
        
        return True

def main(stdscr):
    """Main entry point for curses wrapper"""
    editor = BashEditor(stdscr)
    
    import sys
    if len(sys.argv) > 1:
        editor.load_file(sys.argv[1])
    
    editor.run()

def cli_main():
    """CLI entry point for pip installation"""
    curses.wrapper(main)

if __name__ == "__main__":
    curses.wrapper(main)
