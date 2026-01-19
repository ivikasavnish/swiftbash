# Publishing SwiftBash IDE

## 📦 Package is Built and Ready!

Your package is now:
- ✅ Git repository initialized
- ✅ Initial commit made
- ✅ Pip package built (tar.gz and wheel)
- ✅ All files organized

## 🚀 Step 1: Push to GitHub

### Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `swiftbash`
3. Description: "A visual, interactive Bash IDE with line-by-line evaluation and variable tracking"
4. Set to **Public**
5. **Don't** initialize with README (we already have one)
6. Click "Create repository"

### Push Your Code

```bash
cd /Users/vikasavnish/swiftbash

# Add remote (replace 'yourusername' with your GitHub username)
git remote add origin https://github.com/yourusername/swiftbash.git

# Push to GitHub
git push -u origin main
```

### Update URLs in Package Files

After creating the repo, update these files with your actual GitHub username:

1. **setup.py** - Line 13:
   ```python
   url="https://github.com/YOURUSERNAME/swiftbash",
   ```

2. **pyproject.toml** - Lines 38-41:
   ```toml
   Homepage = "https://github.com/YOURUSERNAME/swiftbash"
   Repository = "https://github.com/YOURUSERNAME/swiftbash"
   ```

Then commit and push:
```bash
git add setup.py pyproject.toml
git commit -m "Update GitHub URLs"
git push
```

## 📦 Step 2: Publish to PyPI

### Create PyPI Account

1. Go to https://pypi.org/account/register/
2. Create account
3. Verify email

### Get API Token

1. Go to https://pypi.org/manage/account/
2. Scroll to "API tokens"
3. Click "Add API token"
4. Name: "swiftbash"
5. Scope: "Entire account" or specific to "swiftbash" project
6. Copy the token (starts with `pypi-`)

### Install Publishing Tools

```bash
python3 -m pip install --upgrade twine
```

### Upload to PyPI

```bash
cd /Users/vikasavnish/swiftbash

# Upload to PyPI
python3 -m twine upload dist/*

# When prompted:
# Username: __token__
# Password: (paste your API token here)
```

### Test Installation

```bash
# In a new terminal or after uninstalling local version
pip install swiftbash

# Run it
swiftbash
```

## 🎉 Step 3: Announce

### Update README with Installation Instructions

Add this section to the top of README.md:

```markdown
## Installation

### From PyPI (Recommended)

```bash
pip install swiftbash
```

### From Source

```bash
git clone https://github.com/yourusername/swiftbash.git
cd swiftbash
pip install -e .
```

## Quick Start

```bash
swiftbash                              # Start with empty editor
swiftbash script.sh                    # Edit existing script
swiftbash --help                       # Show help
```
\`\`\`

### Create Release on GitHub

1. Go to your repo on GitHub
2. Click "Releases" → "Create a new release"
3. Tag: `v1.0.0`
4. Title: "SwiftBash IDE v1.0.0 - Initial Release"
5. Description:
   ```markdown
   ## 🎉 Initial Release

   SwiftBash IDE is a visual, interactive Bash development environment.

   ### Features
   - Three-pane layout (editor, variables, output/cheatsheet)
   - Line-by-line evaluation with context preservation
   - Real-time variable tracking
   - Built-in cheatsheets for 12 common commands
   - Syntax highlighting
   - 6 example scripts

   ### Installation
   ```bash
   pip install swiftbash
   ```

   ### Documentation
   - [Quick Start](QUICKSTART.md)
   - [Reference](REFERENCE.md)
   - [Layout Guide](LAYOUT.md)

   ### What's New
   See [ENHANCEMENTS.md](ENHANCEMENTS.md) for details.
   ```
6. Attach the wheel file from `dist/swiftbash-1.0.0-py3-none-any.whl`
7. Click "Publish release"

## 📢 Share

Share on:
- Reddit: r/Python, r/bash, r/commandline
- Hacker News
- Dev.to
- Twitter/X
- LinkedIn

Sample post:
```
🚀 Just released SwiftBash IDE v1.0.0!

A visual, interactive Bash development environment with:
✨ Three-pane layout
✨ Line-by-line evaluation
✨ Real-time variable tracking
✨ Built-in command cheatsheets
✨ Syntax highlighting

Install: pip install swiftbash
GitHub: https://github.com/yourusername/swiftbash

#bash #shell #ide #python #opensource
```

## 📊 Package Info

**Built packages:**
- Source: `dist/swiftbash-1.0.0.tar.gz`
- Wheel: `dist/swiftbash-1.0.0-py3-none-any.whl`

**Entry point:**
- Command: `swiftbash`
- Module: `swiftbash.bash_ide:main`

**Requirements:**
- Python >=3.6
- No external dependencies (uses only stdlib)

**Supported platforms:**
- Linux
- macOS
- BSD
- Any Unix-like system with Python 3.6+

## 🔧 Maintenance

### Version Bumping

When ready for v1.0.1:

1. Update version in:
   - `setup.py` (line 6)
   - `pyproject.toml` (line 6)
   - `swiftbash/__init__.py` (line 14)

2. Commit:
   ```bash
   git add setup.py pyproject.toml swiftbash/__init__.py
   git commit -m "Bump version to 1.0.1"
   git tag v1.0.1
   git push && git push --tags
   ```

3. Rebuild and upload:
   ```bash
   rm -rf dist/
   python3 -m build
   python3 -m twine upload dist/*
   ```

### Adding Features

1. Create feature branch:
   ```bash
   git checkout -b feature/new-feature
   ```

2. Make changes, commit

3. Push and create PR:
   ```bash
   git push -u origin feature/new-feature
   ```

4. Merge to main and release

## ✅ Checklist

Before publishing:
- [ ] All tests pass
- [ ] Documentation is complete
- [ ] README has installation instructions
- [ ] LICENSE file exists
- [ ] GitHub repository created
- [ ] GitHub URLs updated in package files
- [ ] PyPI account created
- [ ] API token obtained
- [ ] Package builds without errors
- [ ] Package uploaded to PyPI
- [ ] Installation tested: `pip install swiftbash`
- [ ] GitHub release created
- [ ] Announcement posted

---

**Ready to publish?** Follow the steps above! 🚀
