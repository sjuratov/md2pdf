# Task 005: Command-Line Interface (CLI)

## Description
Implementation of a professional command-line interface using Click framework that provides users with an intuitive way to convert Markdown files to PDF with configurable options. The CLI supports file input/output paths, style template selection, and custom CSS, with comprehensive help documentation.

## Dependencies
- 001-task-project-scaffolding
- 002-task-markdown-html-converter
- 003-task-pdf-generation-engine
- 004-task-conversion-orchestration

## Technical Requirements
- Click-based CLI with command decorator (`@click.command()`)
- Required positional argument for input markdown file with existence validation
- Optional arguments:
  - `-o/--output` - Custom output PDF file path
  - `-s/--style` - Style template choice (professional/modern/minimal)
  - `-c/--css` - Custom CSS file path
- Path type validation using `click.Path()` with `path_type=Path`
- Input file existence check (`exists=True`)
- Default output path logic (output/filename.pdf)
- Choice validation for style templates (case-insensitive)
- Comprehensive docstring with usage examples
- Error handling with appropriate exit codes (exit code 1 for failures)
- User-friendly error messages via Click's error formatting

## Implementation Evidence
- `md2pdf.py` lines 108-154 - CLI implementation
  - `@click.command()` decorator (line 108)
  - `@click.argument()` for input file (line 109)
  - `@click.option()` decorators for all options (lines 110-117)
  - `main()` function with typed parameters (line 118)
  - Comprehensive docstring with examples (lines 119-130)
  - Default output path logic (lines 133-134)
  - Converter instantiation (line 137)
  - Error handling for `ClickException` and general exceptions (lines 140-146)
  - Exit code handling via `sys.exit(1)` (lines 143, 146)
- `md2pdf.py` lines 149-150 - Entry point guard (`if __name__ == '__main__'`)

## Acceptance Criteria
**Based on observable behavior in implementation:**
- ✅ Input file must be provided as required argument (verified by `@click.argument()` line 109)
- ✅ Input file existence is validated before processing (verified by `exists=True` parameter line 109)
- ✅ Output path defaults to `output/<input_filename>.pdf` if not specified (verified in logic lines 133-134)
- ✅ Style template must be one of: professional, modern, minimal (verified by `click.Choice()` line 112)
- ✅ Style selection is case-insensitive (verified by `case_sensitive=False` line 113)
- ✅ Default style is "professional" (verified by `default='professional'` line 113)
- ✅ Custom CSS file path can be provided and is validated for existence (verified by `exists=True` line 116)
- ✅ Help text includes usage examples (verified in docstring lines 119-130)
- ✅ Errors result in exit code 1 (verified in exception handlers lines 143, 146)
- ✅ Error messages are displayed to stderr (verified by `err=True` parameters lines 142, 145)
- ✅ Script can be run directly or imported (verified by `if __name__ == '__main__'` guard line 149)

## Testing Requirements
⚠️ **NO TESTS FOUND:**
- No unit tests for CLI argument parsing
- No tests for default value behavior
- No tests for validation logic (file existence, choice validation)
- No tests for error handling and exit codes
- No integration tests invoking the CLI
- **Coverage:** 0%
