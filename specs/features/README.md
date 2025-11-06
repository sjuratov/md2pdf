# Feature Requirements - Overview

This directory contains Feature Requirements Documents (FRDs) reverse-engineered from the existing developer task specifications in the brownfield md2pdf project. These FRDs describe **WHAT** the system does from a product perspective, not **HOW** it's implemented.

## Purpose

These FRDs were created following the brownfield FRD workflow (#file:../.github/prompts/frd-brown.prompt.md), which synthesizes product-level feature documentation from existing developer tasks. Each FRD focuses on user capabilities, business value, and observable behaviors rather than technical implementation details.

## Feature Inventory

The md2pdf tool provides the following user-facing features:

### 1. [Document Conversion](./document-conversion.md)
**Core conversion capability**

Transforms Markdown documents into professional, print-ready PDF files with proper formatting, typography, and layout. Handles the complete pipeline from reading Markdown source files through HTML conversion to styled PDF generation.

**Key Capabilities:**
- Advanced Markdown parsing (tables, code blocks, footnotes, smart typography)
- UTF-8 support for international characters
- HTML5 generation with proper document structure
- PDF rendering with complex CSS features
- Automatic directory creation
- Progress feedback and file size reporting

**Status:** ✅ Complete (no tests)

**Tasks:** 001, 002, 003, 004

---

### 2. [Command-Line Interface](./command-line-interface.md)
**User interaction layer**

Provides an intuitive terminal-based interface for converting Markdown files to PDF with configurable options. Enables batch processing, scripting, and workflow automation.

**Key Capabilities:**
- Required input file argument with validation
- Optional output path with smart defaults
- Style template selection (professional/modern/minimal)
- Custom CSS file support
- Comprehensive help documentation
- Error handling with appropriate exit codes

**Status:** ✅ Complete (no tests)

**Tasks:** 005

---

### 3. [Document Style Templates](./document-style-templates.md)
**Professional styling options**

Three professionally-designed CSS templates that transform Markdown content into polished, print-ready PDFs targeting different use cases and aesthetic preferences.

**Templates:**
- **Professional**: Traditional corporate styling with Microsoft blue accents (compact, 2-3 pages)
- **Modern**: Bold contemporary design with large typography (generous whitespace)
- **Minimal**: Clean content-focused serif typography (elegant, timeless)

**Key Capabilities:**
- A4 page size with optimized margins per template
- Page numbering (varied by template)
- Print optimization with page break control
- Complete typography hierarchy support
- Table, code block, and list formatting

**Status:** ✅ Complete (no tests)

**Tasks:** 006, 007, 008

---

### 4. [Documentation and Examples](./documentation-and-examples.md)
**Learning and reference materials**

Comprehensive documentation and sample content that enables users to quickly understand installation, usage, customization, and troubleshooting.

**Key Capabilities:**
- Multi-platform installation instructions (macOS, Linux, Windows)
- uv package manager setup with rationale
- Multiple usage examples demonstrating all features
- Style template descriptions with target audiences
- Customization guidance for CSS creation
- Troubleshooting guide for common issues
- Real professional CV sample demonstrating proper formatting

**Status:** ✅ Complete / ⚠️ Sample CV contains actual personal data

**Tasks:** 009

---

## Infrastructure (Not User-Facing Features)

**Task 001: Project Scaffolding** - Infrastructure and dependency management, not a discrete user feature

---

## Feature Coverage Summary

| Feature | Status | Test Coverage | Implementation Quality |
|---------|--------|---------------|----------------------|
| Document Conversion | ✅ Complete | ⚠️ 0% | Excellent functionality, no tests |
| Command-Line Interface | ✅ Complete | ⚠️ 0% | Excellent UX, no tests |
| Document Style Templates | ✅ Complete | ⚠️ 0% | Professional quality, no validation |
| Documentation & Examples | ✅ Complete | ⚠️ 0% | Comprehensive, privacy concern in sample |

**Overall Assessment:**
- All user-facing features are complete and functional
- Implementation quality is high with good error handling and UX
- **Critical Gap:** Zero test coverage across all features
- **Minor Issue:** Sample CV should use anonymized/fictional data

---

## Traceability Matrix

| Feature | Tasks | Lines of Evidence |
|---------|-------|------------------|
| Document Conversion | 001, 002, 003, 004 | md2pdf.py (lines 14-105), dependencies |
| Command-Line Interface | 005 | md2pdf.py (lines 108-154) |
| Document Style Templates | 006, 007, 008 | styles/cv_professional.css, cv_modern.css, cv_minimal.css |
| Documentation & Examples | 009 | README.md (258 lines), input/cv.md |

---

## Next Steps

Following the Spec Driven Development (SDD) brownfield workflow, the next phase is:

**Create Product Requirements Document (PRD)** using #file:../.github/prompts/prd-brown.prompt.md

The PRD will synthesize these four FRDs into a cohesive product vision document that describes the overall md2pdf tool's purpose, target users, competitive positioning, and product strategy.

---

## Document Standards

All FRDs in this directory follow the brownfield FRD template and include:

1. **Feature Title and Overview** - What the feature enables and why it exists
2. **User Stories** - Based on actual implemented functionality (no fabrication)
3. **Functional Requirements** - User-observable behaviors (WHAT, not HOW)
4. **Acceptance Criteria** - Measurable criteria with honesty about gaps
5. **Non-Functional Requirements** - Observable quality attributes
6. **Dependencies & Constraints** - Feature relationships and limitations
7. **Task Traceability** - Links to implementing tasks with evidence
8. **Implementation Status** - Honest assessment of completeness

All statements are evidence-based, traceable to task files, and focused on product perspective rather than technical implementation.
