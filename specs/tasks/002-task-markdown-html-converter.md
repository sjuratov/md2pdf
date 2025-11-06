# Task 002: Core Markdown to HTML Converter Class

## Description
Implementation of the `MarkdownToPDFConverter` class that serves as the core engine for converting Markdown files to HTML with professional formatting. This class handles file I/O, Markdown parsing with advanced features, and HTML generation with proper document structure.

## Dependencies
- 001-task-project-scaffolding

## Technical Requirements
- Object-oriented Python class (`MarkdownToPDFConverter`)
- Configurable style template selection (professional/modern/minimal)
- Markdown parsing with `markdown2` library supporting:
  - Fenced code blocks
  - Tables
  - Break on newline
  - Header IDs
  - Footnotes
  - Smarty-pants (smart quotes and dashes)
- UTF-8 file encoding support for international characters
- Error handling for file reading operations
- HTML generation with proper DOCTYPE and meta tags
- Path handling using `pathlib.Path` for cross-platform compatibility
- Base directory resolution for relative path handling

## Implementation Evidence
- `md2pdf.py` lines 14-66 - `MarkdownToPDFConverter` class definition
  - `__init__()` method (lines 17-19) - Constructor with style template parameter
  - `read_markdown()` method (lines 21-26) - Markdown file reading with error handling
  - `read_css()` method (lines 28-33) - CSS file reading with error handling
  - `markdown_to_html()` method (lines 35-61) - Markdown to HTML conversion with extras
- Class uses `click.ClickException` for user-friendly error messaging
- HTML template structure includes proper lang attribute and UTF-8 charset declaration

## Acceptance Criteria
**Based on observable behavior in implementation:**
- ✅ Markdown files can be read with UTF-8 encoding (verified in `read_markdown()` method lines 23-26)
- ✅ Markdown parsing includes advanced features like code blocks, tables, and smart typography (verified in `extras` list lines 36-43)
- ✅ Generated HTML includes proper DOCTYPE, html/head/body structure (verified in HTML template lines 46-58)
- ✅ File read errors are caught and converted to user-friendly exceptions (verified in exception handlers lines 25-26, 32-33)
- ✅ Style template parameter is configurable at initialization (verified in `__init__` line 18)
- ✅ Paths are handled using `pathlib.Path` for cross-platform support (verified by `Path` usage throughout)
- ⚠️ **NO EXPLICIT VALIDATION**: No validation for empty markdown files or malformed markdown syntax

## Testing Requirements
⚠️ **NO TESTS FOUND:**
- No unit tests for `MarkdownToPDFConverter` class
- No test coverage for markdown parsing edge cases
- No tests for error handling scenarios
- No tests for HTML generation output validation
- **Coverage:** 0%
