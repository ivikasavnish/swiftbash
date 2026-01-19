from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="swiftbash",
    version="1.0.0",
    author="SwiftBash Contributors",
    author_email="",
    description="A visual, interactive Bash IDE with line-by-line evaluation and variable tracking",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/ivikasavnish/swiftbash",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console :: Curses",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX",
        "Operating System :: Unix",
        "Operating System :: MacOS",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Debuggers",
        "Topic :: System :: Shells",
        "Topic :: Terminals",
        "Topic :: Text Editors :: Integrated Development Environments (IDE)",
    ],
    python_requires=">=3.6",
    install_requires=[],
    entry_points={
        "console_scripts": [
            "swiftbash=swiftbash.bash_ide:cli_main",
        ],
    },
    include_package_data=True,
    package_data={
        "swiftbash": ["examples/*.sh"],
    },
    keywords="bash shell ide editor debugger terminal curses development",
    project_urls={
        "Bug Reports": "https://github.com/ivikasavnish/swiftbash/issues",
        "Source": "https://github.com/ivikasavnish/swiftbash",
        "Documentation": "https://github.com/ivikasavnish/swiftbash#readme",
    },
)
