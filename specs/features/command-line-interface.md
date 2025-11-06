# Command-Line Interface

## Overview
The command-line interface feature provides users with an intuitive, terminal-based way to convert Markdown files to PDF with configurable options. Users can specify input files, customize output locations, select style templates, and apply custom CSS styling through simple command-line arguments.

**Business Purpose**: Provide a simple, efficient command-line tool that integrates into users' workflows, enabling batch processing, scripting, and automation of document conversion tasks.

## User Stories

Based on implemented functionality:

- **As a user**, I want to convert Markdown to PDF from the command line, so that I can integrate conversion into my workflow
- **As a user**, I want sensible defaults for output paths, so that I don't have to specify every option for simple conversions
- **As a user**, I want to choose from predefined style templates, so that I can quickly create professional-looking documents
- **As a user**, I want to provide custom CSS files, so that I can use my own branding and styling
- **As a user**, I want validation of my inputs before conversion starts, so that I catch errors early
- **As a user**, I want comprehensive help documentation, so that I can learn how to use the tool without reading external documentation
- **As a user**, I want clear error messages, so that I can quickly fix problems when conversion fails

## Functional Requirements

### Command Structure
- Tool is invoked from command line using Python script
- Input Markdown file is provided as required positional argument
- Options are provided using flag syntax (-o, -s, -c)
- Help documentation accessible via --help flag

### Input Validation
- Input file path must be provided (required argument)
- Input file existence is validated before conversion begins
- Invalid input file paths result in clear error message
- File path validation occurs before any processing

### Output Path Management
- Output path can be specified using -o or --output flag
- When output path is not specified, default path is generated:
  - Default directory: `output/`
  - Default filename: input filename with .pdf extension
- Output paths support absolute and relative paths
- Parent directories are created automatically if needed

### Style Template Selection
- Style template can be selected using -s or --style flag
- Three predefined templates available:
  - `professional` - Corporate and executive resumes
  - `modern` - Tech roles and creative positions  
  - `minimal` - Academic CVs and minimalist aesthetic
- Template selection is case-insensitive (Professional, PROFESSIONAL, professional all work)
- Default style is "professional" when not specified
- Invalid template names result in error with list of valid options

### Custom CSS Support
- Custom CSS file path can be specified using -c or --css flag
- Custom CSS file existence is validated before conversion
- Custom CSS overrides default template styling
- Invalid CSS file paths result in clear error message

### Help Documentation
- Comprehensive help text accessible via --help flag
- Help includes:
  - Tool description and purpose
  - Usage syntax and examples
  - Description of each option with defaults
  - Multiple usage examples for common scenarios
- Help text is formatted for readability in terminal

### Error Handling
- All errors result in non-zero exit code (exit code 1)
- Error messages are written to stderr (not stdout)
- ClickException errors (validation failures) display clean, formatted messages
- Unexpected errors display error type and message
- Application exits gracefully on all errors

### Script Execution
- Script can be run directly from command line
- Script can be imported as module without executing
- Entry point guard prevents execution on import

## Acceptance Criteria

**Basic Invocation:**
- ✅ Given no input file, when tool is invoked, then error message displays and tool exits with code 1
- ✅ Given input file that doesn't exist, when tool is invoked, then validation error displays before processing
- ✅ Given valid input file and no options, when tool is invoked, then PDF is created with professional style in output/ directory

**Output Path:**
- ✅ Given input file `resume.md` and no -o flag, when tool is invoked, then output is created at `output/resume.pdf`
- ✅ Given input file and -o flag with custom path, when tool is invoked, then output is created at specified path
- ✅ Given -o flag with non-existent directory, when tool is invoked, then directories are created automatically

**Style Template:**
- ✅ Given no -s flag, when tool is invoked, then professional style is applied (default)
- ✅ Given -s professional, when tool is invoked, then professional style template is used
- ✅ Given -s modern, when tool is invoked, then modern style template is used
- ✅ Given -s minimal, when tool is invoked, then minimal style template is used
- ✅ Given -s MODERN (uppercase), when tool is invoked, then modern style is applied (case-insensitive)
- ✅ Given -s invalid_style, when tool is invoked, then error displays valid template options

**Custom CSS:**
- ✅ Given -c flag with valid CSS file, when tool is invoked, then custom CSS is applied instead of template
- ✅ Given -c flag with non-existent file, when tool is invoked, then validation error displays before processing
- ✅ Given both -s and -c flags, when tool is invoked, then custom CSS takes precedence over template

**Help Documentation:**
- ✅ Given --help flag, when tool is invoked, then help text displays with usage examples
- ✅ Given --help flag, when help displays, then all options are documented with defaults
- ✅ Given --help flag, when help displays, then tool does not perform conversion

**Error Handling:**
- ✅ Given any error condition, when error occurs, then tool exits with code 1
- ✅ Given validation error, when error occurs, then message is written to stderr with err=True
- ✅ Given unexpected error, when error occurs, then error type and message are displayed
- ✅ Given conversion error, when error occurs, then user-friendly message displays without technical jargon

**Script Execution:**
- ✅ Given script is run directly (python md2pdf.py), when executed, then main() function is called
- ✅ Given script is imported as module, when imported, then main() function is not automatically executed

## Non-Functional Requirements

**Usability:**
- Command-line options follow standard Unix conventions (short and long forms)
- Help text is clear and includes practical examples
- Error messages are actionable and avoid technical jargon
- Case-insensitive template selection improves user experience
- Sensible defaults minimize required arguments for common use cases

**Reliability:**
- Input validation prevents processing invalid files
- Exit codes follow Unix conventions (0 for success, non-zero for failure)
- Stderr is used appropriately for error messages (not stdout)

**Flexibility:**
- Both absolute and relative paths supported for all file arguments
- Custom CSS support enables unlimited styling possibilities
- Default output path behavior reduces typing for common workflows

⚠️ **SHELL INTEGRATION**: No shell completion support for arguments and options

⚠️ **BATCH PROCESSING**: No built-in support for converting multiple files in one invocation

## Dependencies & Constraints

**Dependencies:**
- Requires Click framework for CLI functionality
- Requires MarkdownToPDFConverter class from document conversion feature (Task 002)
- Requires conversion orchestration logic (Task 004)
- Requires style template CSS files (Tasks 006, 007, 008)
- Requires project scaffolding and dependencies (Task 001)

**Constraints:**
- Single file conversion only (no directory or glob pattern support)
- No progress bar for long conversions (only text messages)
- No verbose or quiet mode flags
- No dry-run or preview mode
- No configuration file support (all options via command line)
- Style template path resolution assumes templates are in `styles/` directory relative to script

**Integration Constraints:**
- Script must be run from project root directory for relative paths to work correctly
- Python interpreter must be available in system PATH
- All system dependencies (Pango, Cairo) must be installed separately

## Task Traceability

This feature is implemented by the following task:
- **Task 005**: Command-Line Interface (CLI) (`specs/tasks/005-task-command-line-interface.md`) - Complete CLI implementation with Click framework

## Implementation Status

**Status**: ✅ Complete

**Complete:**
- Full Click-based CLI with all required options implemented
- Input file validation with existence checking
- Output path defaulting logic working correctly
- Style template selection with validation and case-insensitivity
- Custom CSS file support with validation
- Comprehensive help documentation with examples
- Error handling with appropriate exit codes and stderr output
- Entry point guard for safe module importing
- Path type validation using Click's Path type
- Choice validation for style templates

**Strengths:**
- Excellent help documentation with multiple usage examples
- Clean separation between CLI layer and business logic
- User-friendly error messages without technical details
- Case-insensitive template selection improves usability
- Sensible defaults reduce cognitive load for simple use cases
- Proper use of stderr for error messages

**Testing:**
- ⚠️ **NO TESTS**: Zero test coverage for CLI functionality
- ⚠️ **NO VALIDATION**: No unit tests for argument parsing logic
- ⚠️ **NO VALIDATION**: No tests for default value behavior
- ⚠️ **NO VALIDATION**: No tests for validation logic (file existence, choice validation)
- ⚠️ **NO VALIDATION**: No integration tests simulating CLI invocation
- ⚠️ **NO VALIDATION**: No tests for error handling and exit codes

**Recommendations:**
- Add CLI unit tests using Click's CliRunner test utility
- Add integration tests for complete command invocation scenarios
- Add tests for all validation edge cases
- Add tests verifying exit codes and stderr output
- Consider adding batch processing support (multiple input files)
- Consider adding verbose/quiet mode flags
- Consider adding shell completion support
- Consider adding configuration file support for default options
- Add dry-run mode for previewing conversion without execution
