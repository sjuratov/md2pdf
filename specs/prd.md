# md2pdf - Markdown to PDF Converter

## Product Overview

md2pdf is a command-line tool that transforms Markdown documents into professional, print-ready PDF files with elegant styling and typography. The tool eliminates the complexity of traditional document creation by allowing users to write content in simple Markdown format and convert it to polished PDFs suitable for professional use, particularly CVs, resumes, and formal documents.

**Purpose**: Enable professionals, academics, and job seekers to create beautifully formatted PDF documents from plain text Markdown files without requiring expertise in document design software or complex formatting tools.

**Target Users**: 
- Job seekers creating CVs and resumes for various industries
- Professionals maintaining up-to-date career documents
- Academics preparing CVs and publication lists
- Developers and technical professionals who prefer text-based workflows
- Anyone who values simplicity and version control for document management

**Value Proposition**: Transform plain Markdown text into professional PDFs in seconds with three expertly-designed style templates, eliminating the need for Word processors, design software, or manual formatting while maintaining full content control and version-control compatibility.

## Problem Statement

Professionals creating CVs and resumes face a common dilemma: traditional document editors like Microsoft Word or Google Docs are powerful but complex, prone to formatting inconsistencies, difficult to version control, and often produce overly-styled or cluttered documents. Design tools like Adobe InDesign produce beautiful results but require significant expertise and time investment.

**Current State**: Users struggle with:
- **Formatting Complexity**: Fighting with document editors to maintain consistent styling
- **Version Control Issues**: Binary file formats that can't be tracked in Git or similar systems
- **Time Waste**: Spending hours tweaking margins, fonts, and spacing instead of focusing on content
- **Portability Problems**: Documents that look different across platforms and software versions
- **Over-Styling Temptation**: Access to hundreds of fonts and design options leading to unprofessional results
- **Limited Customization**: Difficulty applying organization branding or personal style consistently

**Desired State**: Users can:
- Write content in plain text Markdown (version-control friendly, simple, portable)
- Convert to professional PDF in one command with consistent styling
- Choose from expertly-designed templates matching their industry/aesthetic
- Focus on content quality rather than formatting details
- Maintain documents in text format for easy editing and collaboration
- Generate updated PDFs instantly when content changes

## Goals & Success Criteria

### Business Goals
⚠️ **INFERRED FROM FEATURES** - These goals are inferred from implemented functionality:

1. **Simplify Document Creation**: Reduce time spent on formatting from hours to minutes
2. **Democratize Professional Design**: Make expert-level document styling accessible without design skills
3. **Enable Developer-Friendly Workflows**: Support text-based, version-control-friendly document management
4. **Provide Industry-Appropriate Styling**: Offer templates matching different professional contexts (corporate, tech, academic)

### User Goals
Based on user stories from FRDs:

1. **Job Seekers**: Create professional CVs that meet industry standards with minimal effort (from document-conversion, document-style-templates FRDs)
2. **Professionals**: Maintain up-to-date resumes using simple text files and Git version control (from document-conversion, command-line-interface FRDs)
3. **Technical Users**: Integrate document generation into automated workflows and scripts (from command-line-interface FRD)
4. **Style-Conscious Users**: Apply appropriate aesthetic for target industry without design expertise (from document-style-templates FRD)
5. **Learners**: Quickly understand and use the tool with minimal documentation reading (from documentation-and-examples FRD)

### Success Metrics
⚠️ **INFERRED FROM FEATURES** - Actual metrics not documented:

- **Time to First PDF**: Users create their first professional PDF within 10 minutes of installation
- **Conversion Speed**: Typical CV (2-3 pages) converts in under 3 seconds
- **User Satisfaction**: Templates produce professional results without customization
- **Adoption**: Users prefer Markdown workflow over traditional document editors for CV maintenance

**Note**: Success metrics should be validated with actual user feedback and usage data.

## Scope

### In Scope
Based on implemented features (`specs/features/`):

- **Document Conversion** (Features: document-conversion)
  - Markdown to PDF conversion with advanced formatting support
  - UTF-8 support for international characters
  - Tables, code blocks, footnotes, and smart typography
  - HTML5 intermediate generation with proper document structure
  
- **Professional Styling** (Features: document-style-templates)
  - Three expertly-designed CSS templates (Professional, Modern, Minimal)
  - A4 page formatting with optimized margins
  - Print-ready output with page break control
  - Industry-specific aesthetics (corporate, tech, academic)
  
- **Command-Line Interface** (Features: command-line-interface)
  - Simple CLI for single-file conversion
  - Template selection and custom CSS support
  - Smart output path defaults
  - Comprehensive help and error handling
  
- **User Support** (Features: documentation-and-examples)
  - Multi-platform installation guidance
  - Usage examples and best practices
  - Troubleshooting documentation
  - Real CV sample demonstrating proper formatting

### Out of Scope
- Batch conversion of multiple files in single command
- Web-based or GUI interface
- Real-time preview or WYSIWYG editing
- Template customization UI or configuration files
- Watermarks, headers/footers beyond template defaults
- Non-PDF output formats (DOCX, HTML, etc.)
- Page sizes other than A4 (no US Letter or custom sizes)
- Collaborative editing or cloud storage integration
- Template marketplace or sharing platform
- Interactive form fields in PDFs

### Incomplete / Partially Implemented
- ⚠️ **Test Coverage**: Zero automated tests across all features (see all FRDs for details)
- ⚠️ **Input Validation**: Limited validation of malformed Markdown or empty files (see document-conversion FRD)
- ⚠️ **Sample Data Privacy**: Sample CV contains actual personal data rather than anonymized example (see documentation-and-examples FRD)
- ⚠️ **Error Context**: Generic error messages from libraries without detailed debugging context (noted in BROWNFIELD_SUMMARY)

## High-Level Requirements

- **[REQ-1] Markdown to PDF Conversion**
  - Description: Users must be able to convert Markdown documents to print-quality PDF files with proper formatting, typography, and layout preservation
  - Features: document-conversion
  - Status: ✅ Complete

- **[REQ-2] Professional Styling Options**
  - Description: Users must be able to choose from multiple professionally-designed style templates or provide custom CSS to match their industry and aesthetic preferences
  - Features: document-style-templates, command-line-interface (template selection)
  - Status: ✅ Complete

- **[REQ-3] Command-Line Workflow Integration**
  - Description: Users must be able to convert documents via command-line interface with configurable options, enabling scripting and automation
  - Features: command-line-interface
  - Status: ✅ Complete

- **[REQ-4] User Guidance and Support**
  - Description: Users must have access to comprehensive documentation, examples, and troubleshooting guidance to successfully install and use the tool
  - Features: documentation-and-examples
  - Status: ✅ Complete / ⚠️ Sample data privacy concern

- **[REQ-5] Cross-Platform Compatibility**
  - Description: Tool must work reliably on macOS, Linux, and Windows with appropriate installation guidance for each platform
  - Features: document-conversion (pathlib usage), documentation-and-examples (multi-platform docs)
  - Status: ✅ Complete

- **[REQ-6] Advanced Markdown Support**
  - Description: Users must be able to use advanced Markdown features (tables, code blocks, footnotes, smart typography) with proper PDF rendering
  - Features: document-conversion (markdown2 extensions)
  - Status: ✅ Complete

## User Stories

Synthesized from feature-level user stories (`specs/features/`):

### Job Seeker / Professional
- As a job seeker, I want to convert my Markdown CV to a professional PDF in seconds, so that I can focus on content rather than formatting
  - Supported by: document-conversion, command-line-interface, document-style-templates

- As a professional, I want to choose a style template matching my target industry (corporate, tech, academic), so that my CV meets industry expectations
  - Supported by: document-style-templates, command-line-interface

- As a professional maintaining my CV over time, I want to keep my CV in version-controlled Markdown format, so that I can track changes and collaborate easily
  - Supported by: document-conversion (text-based input), command-line-interface (automation support)

### Technical User / Developer
- As a developer, I want a command-line tool I can integrate into scripts and workflows, so that I can automate document generation
  - Supported by: command-line-interface, document-conversion

- As a technical user, I want sensible defaults for output paths and styling, so that simple conversions require minimal typing
  - Supported by: command-line-interface (default output path, default template)

- As a user who values customization, I want to provide my own CSS file, so that I can apply custom branding or styling
  - Supported by: command-line-interface (custom CSS option), document-style-templates (CSS-based architecture)

### New User / Learner
- As a new user, I want clear installation instructions for my operating system, so that I can set up the tool without technical difficulties
  - Supported by: documentation-and-examples

- As a learner, I want to see a real CV example with proper Markdown formatting, so that I can understand best practices
  - Supported by: documentation-and-examples (sample CV)

- As a user encountering issues, I want troubleshooting guidance, so that I can resolve common problems independently
  - Supported by: documentation-and-examples (troubleshooting section)

### International User
- As an international user, I want UTF-8 support in my PDFs, so that I can create documents in any language
  - Supported by: document-conversion (UTF-8 encoding, WeasyPrint rendering)

- As a user writing technical documentation, I want tables, code blocks, and footnotes to render correctly, so that I can create comprehensive documents
  - Supported by: document-conversion (markdown2 extensions), document-style-templates (element styling)

⚠️ **NOTE**: User stories synthesized from implemented features. Original product vision may have included additional user types or use cases not evident in current implementation.

## Assumptions & Constraints

### Assumptions Made During Analysis
These assumptions were made when synthesizing this PRD from existing features:

1. **Primary Use Case**: CV/resume generation is the primary use case based on feature emphasis, sample content, and template design choices
2. **Target User Sophistication**: Users are comfortable with command-line tools and Markdown syntax (technical literacy assumed)
3. **Document Size**: Tool optimized for CV-length documents (2-5 pages typical) based on template spacing and design
4. **Output Medium**: PDFs intended for both digital viewing and physical printing based on print optimization in templates
5. **Single-User Workflow**: Designed for individual use rather than team collaboration (no multi-user features)
6. **Markdown Familiarity**: Users already know or can quickly learn Markdown (no Markdown tutorial included)

### Technical Constraints
(From FRD analysis):

- **A4 Page Size Only**: All templates use A4 format; no US Letter or custom page sizes - referenced in document-style-templates FRD
- **WeasyPrint Dependencies**: Requires system-level dependencies (Cairo, Pango, GDK-Pixbuf) that must be installed separately - referenced in document-conversion FRD, documentation-and-examples FRD
- **CSS Feature Support**: Styling limited to WeasyPrint's CSS subset (not full modern CSS) - referenced in document-style-templates FRD
- **Python Requirement**: Requires Python 3.14+ installation - referenced in documentation-and-examples FRD
- **Single File Only**: CLI processes one file at a time (no batch or directory conversion) - referenced in command-line-interface FRD
- **Path Resolution**: Script must be run from project root for relative paths to work correctly - referenced in command-line-interface FRD

### Business Constraints
(From FRD analysis):

- **Open Source / Free Tool**: No apparent business model; appears to be utility tool or open-source project (inferred from structure)
- **No Cloud Services**: Entirely local processing; no cloud API or service dependencies (inferred from architecture)

### Areas Requiring Clarification

- **Target Market Size**: Is this intended for broad public use, internal use, or specific community (e.g., developers)?
- **Business Model**: If commercial, what is the monetization strategy? If open-source, what is the maintenance model?
- **Competitive Position**: How does this differentiate from existing Markdown-to-PDF tools (Pandoc, Prince XML, etc.)?
- **Feature Priorities**: Which features should be enhanced first? (batch processing, more templates, GUI, etc.)
- **Success Definition**: What metrics would indicate this product is successful?
- **Document Types**: Should support expand beyond CVs to other document types (reports, articles, books)?
- **Template Strategy**: Should template library expand? Should users be able to share templates?
- **Internationalization**: Beyond UTF-8 support, should UI/documentation be translated?

## Feature Traceability

This PRD is synthesized from the following features:

1. **document-conversion** (`specs/features/document-conversion.md`)
   - Status: ✅ Complete (no tests)
   - Contributes to: REQ-1, REQ-5, REQ-6
   - Core capability enabling Markdown to PDF transformation

2. **command-line-interface** (`specs/features/command-line-interface.md`)
   - Status: ✅ Complete (no tests)
   - Contributes to: REQ-2, REQ-3
   - User interaction layer enabling workflow integration

3. **document-style-templates** (`specs/features/document-style-templates.md`)
   - Status: ✅ Complete (no tests)
   - Contributes to: REQ-2, REQ-6
   - Professional styling system with industry-specific aesthetics

4. **documentation-and-examples** (`specs/features/documentation-and-examples.md`)
   - Status: ✅ Complete / ⚠️ Sample data privacy concern
   - Contributes to: REQ-4, REQ-5
   - User guidance enabling self-service learning and troubleshooting

**Total Features Analyzed**: 4
**Complete**: 4 | **Partial**: 0 | **Incomplete**: 0

**Note**: All features are functionally complete but lack automated test coverage.

## Product Status Assessment

### Overall Status
md2pdf represents a **complete, functional Markdown-to-PDF conversion tool** with excellent core capabilities and user experience. The product successfully delivers on its core promise: transforming Markdown documents into professional PDFs with minimal user effort. The foundation is solid, with clean architecture, comprehensive documentation, and professional styling options.

However, the product **lacks production-readiness indicators** such as automated testing, robust input validation, and CI/CD infrastructure. This suggests the product may be in **MVP or proof-of-concept stage**, successfully demonstrating value but not yet hardened for production use or broad distribution.

### Strengths
- **Complete Core Functionality**: All four major features fully implemented and working
- **Excellent User Experience**: Intuitive CLI with sensible defaults, clear error messages, and emoji feedback
- **Professional Output Quality**: Three well-designed templates produce genuinely professional-looking PDFs
- **Comprehensive Documentation**: 258-line README covers installation, usage, customization, and troubleshooting
- **Modern Python Tooling**: Uses uv package manager, pathlib for cross-platform compatibility, and contemporary best practices
- **Clean Architecture**: Clear separation between CLI, conversion engine, and styling system
- **Developer-Friendly**: Text-based workflow enables version control and automation
- **Flexible Styling**: Support for both predefined templates and custom CSS

### Gaps & Incomplete Areas
- ⚠️ **Zero Test Coverage**: No unit tests, integration tests, or visual regression tests across entire codebase - Critical gap for production readiness
- ⚠️ **Limited Input Validation**: No checks for empty files, malformed Markdown, or file size limits
- ⚠️ **No CI/CD Pipeline**: No automated build, test, or release infrastructure
- ⚠️ **Single File Only**: No batch conversion or directory processing support
- ⚠️ **A4 Only**: No support for US Letter or custom page sizes (limits US market appeal)
- ⚠️ **No Preview Capability**: Users cannot preview without full PDF generation
- ⚠️ **Sample Data Privacy**: Sample CV contains actual personal data (not placeholder/fictional example)
- ⚠️ **Generic Error Messages**: Library errors passed through without detailed context
- ⚠️ **No Logging System**: Difficult to debug issues without detailed logging
- ⚠️ **Limited Template Options**: Only three templates; no template marketplace or extension mechanism
- ⚠️ **No Configuration Files**: All options must be specified via command-line flags (no .md2pdfrc or similar)

### Recommendations

**Priority 1 - Production Readiness:**
1. **Add Test Coverage**: Implement comprehensive unit and integration tests (target 80%+ coverage)
2. **Add CI/CD Pipeline**: Set up GitHub Actions or similar for automated testing and releases
3. **Enhance Input Validation**: Validate empty files, malformed Markdown, excessive file sizes
4. **Improve Error Context**: Add detailed error messages with debugging information
5. **Implement Logging**: Add structured logging for troubleshooting

**Priority 2 - User Experience Enhancements:**
6. **Add Batch Processing**: Support converting multiple files or directories in one command
7. **Add Preview Mode**: Generate HTML preview without full PDF rendering for quick iteration
8. **Fix Sample Data**: Replace real personal data with fictional "Jane Doe" example
9. **Add US Letter Support**: Include US Letter page size option for American market
10. **Add Configuration File**: Support .md2pdfrc for project-specific defaults

**Priority 3 - Feature Expansion:**
11. **Expand Template Library**: Add more templates (creative, colorful, international variations)
12. **Template Marketplace**: Enable community template sharing (if appropriate for business model)
13. **Add Visual Regression Tests**: Ensure template changes don't break PDF appearance
14. **Add Markdown Validation**: Pre-validate Markdown syntax before conversion
15. **Add PDF Validation**: Verify generated PDFs are well-formed

**Priority 4 - Strategic Clarity:**
16. **Define Target Market**: Clarify primary user segment and use cases
17. **Establish Success Metrics**: Define KPIs and implement tracking
18. **Competitive Analysis**: Document differentiation from Pandoc, Prince XML, etc.
19. **Business Model Decision**: Open-source vs. commercial, maintenance strategy
20. **Roadmap Planning**: Prioritize features based on user research and strategic goals

### Next Steps

1. **Immediate Actions** (This Week):
   - Replace sample CV with fictional example (privacy concern)
   - Set up basic GitHub Actions CI workflow
   - Create issue tracker for known gaps

2. **Short-Term** (1-2 Months):
   - Implement comprehensive test suite (target 80% coverage)
   - Add input validation and improved error handling
   - Add batch processing capability
   - Add US Letter page size support

3. **Medium-Term** (3-6 Months):
   - Conduct user research to validate assumptions
   - Define product strategy and success metrics
   - Implement logging and monitoring
   - Expand template library based on user feedback
   - Add configuration file support

4. **Strategic** (6-12 Months):
   - Decide on business model (open-source vs. commercial)
   - Build template marketplace if appropriate
   - Consider GUI or web interface if user research supports
   - Expand to additional document types beyond CVs
   - Build community or customer base depending on strategy

5. **Stakeholder Engagement**:
   - Present this PRD to product leadership/owner for validation
   - Conduct user interviews to validate assumed use cases and personas
   - Gather competitive intelligence on Markdown-to-PDF tool market
   - Define success criteria and implement metrics tracking

## Appendix: Technology Context

### Why This Technology Stack?

**Python**: Chosen for rich ecosystem of document processing libraries and cross-platform support

**markdown2**: Selected over other Markdown parsers for extensive extension support (tables, code blocks, footnotes, smart typography)

**WeasyPrint**: Professional-grade HTML/CSS to PDF rendering supporting complex CSS features needed for print-quality output

**Click**: Modern CLI framework providing input validation, help generation, and user-friendly error handling

**uv Package Manager**: Recommended for significantly faster dependency installation compared to pip, improving developer and user experience

**Pygments**: Industry-standard syntax highlighting library supporting hundreds of programming languages

### Competitive Landscape Context
⚠️ **INFERRED - REQUIRES VALIDATION**

Based on features, md2pdf appears positioned as:
- **Simpler than Pandoc**: More focused (Markdown→PDF only), easier CLI, better defaults
- **More Accessible than Prince XML**: Free/open-source, lower barrier to entry
- **More Professional than Basic Converters**: Expert-designed templates, print optimization
- **Developer-Friendly**: Text-based workflow, scriptable, version-control friendly

**Potential Differentiation** (requires validation):
- Pre-designed professional templates (vs. generic output)
- CV/resume optimization (vs. general document conversion)
- Simple CLI with sensible defaults (vs. complex configuration)
- Modern Python tooling (vs. older/legacy tools)

This positioning should be validated through user research and competitive analysis.

---

**Document Version**: 1.0 (Initial brownfield reverse-engineering)  
**Created**: November 6, 2025  
**Method**: Synthesized from 4 Feature Requirements Documents (FRDs) using brownfield PRD workflow  
**Status**: Draft - Requires stakeholder validation and user research confirmation
