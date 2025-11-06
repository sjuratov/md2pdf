# Document Style Templates

## Overview
The document style templates feature provides users with three professionally-designed CSS templates that transform Markdown content into polished, print-ready PDF documents. Each template targets specific use cases and aesthetic preferences, from traditional corporate resumes to modern tech CVs to minimalist academic documents.

**Business Purpose**: Enable users to create professional-looking documents without CSS expertise, providing ready-to-use styles that match different industries, roles, and personal branding preferences.

## User Stories

Based on implemented functionality:

- **As a user applying for corporate positions**, I want a professional template with traditional styling, so that my CV meets conservative industry expectations
- **As a user in tech or creative fields**, I want a modern template with bold typography, so that my CV reflects contemporary design trends
- **As an academic or minimalist**, I want a minimal template focused purely on content, so that my CV has a timeless, elegant appearance
- **As a user**, I want templates optimized for A4 paper size, so that my documents print correctly on standard paper
- **As a user**, I want automatic page numbering, so that multi-page documents are properly organized
- **As a user**, I want print-optimized formatting, so that PDFs look professional when printed or viewed on screen
- **As a user**, I want consistent typography and spacing, so that my documents look polished and professional

## Functional Requirements

### Template Selection
- Three distinct style templates available:
  - **Professional**: Corporate/executive styling with Microsoft blue accents
  - **Modern**: Bold, contemporary design with large typography
  - **Minimal**: Clean, content-focused design with serif typography
- Templates are stored as CSS files in the `styles/` directory
- Each template is self-contained in a single CSS file
- Templates can be selected via command-line interface

### Professional Template
- **Target Audience**: Corporate executives, business professionals, traditional industries
- **Design Aesthetic**: Clean, traditional, conservative
- **Key Features**:
  - A4 page size with optimized margins (1.2cm top/bottom, 1.8cm left/right)
  - Page footer with "X of Y" page numbering format
  - Microsoft blue accent color (#0078d4) for headers and links
  - Sans-serif typography (Segoe UI/Arial) at 9.5pt for compact layout
  - Bold section headers (11pt, uppercase) with bottom borders
  - Justified paragraph text for formal appearance
  - Orphan and widow control for professional page breaks
  - Compact spacing optimized for 2-3 page CVs

### Modern Template
- **Target Audience**: Tech professionals, creative roles, designers, developers
- **Design Aesthetic**: Bold, contemporary, minimalist
- **Key Features**:
  - A4 page size with generous margins (1.5cm vertical, 2cm horizontal)
  - Page number in bottom-right corner (simple format)
  - Pure black accent color (#000) for strong visual hierarchy
  - Modern font stack (Inter/system fonts) at 10pt
  - Extra-bold headings (28pt H1, 14pt H2) with heavy font weights (800)
  - Thick 3pt solid borders on section headers
  - Wide letter-spacing on headers for contemporary feel
  - Left-aligned text (not justified) for modern readability

### Minimal Template
- **Target Audience**: Academics, researchers, minimalist professionals
- **Design Aesthetic**: Elegant, timeless, content-focused
- **Key Features**:
  - A4 page size with maximum margins (2cm vertical, 2.5cm horizontal)
  - No page numbering for ultra-minimal appearance
  - Pure black color scheme (#000) throughout
  - Serif typography (Georgia/Times New Roman) at 11pt
  - Light heading weights (regular weight 400) for understated elegance
  - Simple 1pt borders on section headers
  - Generous line-height (1.7) for comfortable reading
  - Traditional underlined links
  - Minimal decorative elements

### Typography Support
All templates support:
- Heading hierarchy (H1-H4) with appropriate sizing and weight
- Paragraph text with proper spacing
- Bold and italic text emphasis
- Unordered and ordered lists with proper indentation
- Blockquotes with distinctive styling
- Horizontal rules for section separation
- Hyperlinks with appropriate styling

### Code and Technical Content
All templates support:
- Fenced code blocks with monospace fonts
- Syntax highlighting styling
- Inline code with background highlighting
- Technical documentation formatting

### Tables
All templates support:
- Table formatting with borders and padding
- Header row styling
- Cell alignment and spacing
- Multi-row and multi-column layouts

### Print Optimization
All templates include:
- `@page` rules for page size and margins
- Page break control (avoiding breaks after headings)
- Orphan and widow control for professional pagination
- Print media query support

## Acceptance Criteria

**Professional Template:**
- ✅ Given professional template selection, when PDF is generated, then A4 page size is used with 1.2cm/1.8cm margins
- ✅ Given professional template, when PDF has multiple pages, then page footer displays "X of Y" format
- ✅ Given professional template, when rendered, then section headers use Microsoft blue (#0078d4) with bottom borders
- ✅ Given professional template, when rendered, then body text uses Segoe UI or Arial at 9.5pt
- ✅ Given professional template, when rendered, then H1 (name) is 20pt bold
- ✅ Given professional template, when rendered, then H2 (sections) is 11pt uppercase
- ✅ Given professional template, when rendered, then paragraph text is justified
- ✅ Given professional template, when rendered, then orphan/widow control is applied to paragraphs

**Modern Template:**
- ✅ Given modern template selection, when PDF is generated, then A4 page size is used with 1.5cm/2cm margins
- ✅ Given modern template, when PDF has multiple pages, then page number appears in bottom-right corner
- ✅ Given modern template, when rendered, then section headers use pure black (#000) with 3pt borders
- ✅ Given modern template, when rendered, then body text uses Inter/system fonts at 10pt
- ✅ Given modern template, when rendered, then H1 (name) is 28pt extra-bold (weight 800)
- ✅ Given modern template, when rendered, then H2 (sections) is 14pt bold uppercase with 1pt letter-spacing
- ✅ Given modern template, when rendered, then paragraph text is left-aligned (not justified)
- ✅ Given modern template, when rendered, then headings use heavy font weights for strong hierarchy

**Minimal Template:**
- ✅ Given minimal template selection, when PDF is generated, then A4 page size is used with 2cm/2.5cm margins
- ✅ Given minimal template, when PDF has multiple pages, then no page numbering appears (ultra-minimal)
- ✅ Given minimal template, when rendered, then pure black (#000) color is used throughout
- ✅ Given minimal template, when rendered, then body text uses Georgia or Times New Roman at 11pt
- ✅ Given minimal template, when rendered, then H1 (name) is 26pt regular weight (400, not bold)
- ✅ Given minimal template, when rendered, then H2 (sections) is 13pt semi-bold with 1pt black border
- ✅ Given minimal template, when rendered, then line-height is generous (1.7) for readability
- ✅ Given minimal template, when rendered, then links are traditionally underlined

**Universal Template Features:**
- ✅ Given any template, when markdown includes tables, then tables render with proper borders and spacing
- ✅ Given any template, when markdown includes code blocks, then code uses monospace font with syntax highlighting support
- ✅ Given any template, when markdown includes lists, then lists have proper indentation and markers
- ✅ Given any template, when markdown includes blockquotes, then blockquotes have distinctive styling
- ✅ Given any template, when PDF spans multiple pages, then page breaks avoid orphaning headings from content
- ✅ Given any template, when rendered, then all heading levels (H1-H4) have distinct styling

## Non-Functional Requirements

**Print Quality:**
- Templates produce high-quality output suitable for printing on professional printers
- Page margins account for typical printer margins
- Color choices work well in both color and black-and-white printing

**Readability:**
- Font sizes chosen for comfortable reading at standard viewing distances
- Line heights and spacing optimize for both screen reading and print
- Color contrast meets accessibility standards for legibility

**Consistency:**
- Templates provide consistent styling across all Markdown elements
- Typography hierarchy is clear and logical in all templates
- Spacing and proportions are harmonious throughout documents

**Flexibility:**
- Templates work well for documents of varying lengths (1-5 pages typical)
- Templates handle different content types (text-heavy, list-heavy, mixed)
- Templates are compatible with WeasyPrint CSS rendering engine

⚠️ **CUSTOMIZATION**: Templates are fixed CSS files with no variable customization support

⚠️ **FONT EMBEDDING**: No verification that specified fonts are available on all systems

## Dependencies & Constraints

**Dependencies:**
- Requires WeasyPrint CSS rendering support (Task 003)
- Requires project scaffolding with styles/ directory (Task 001)
- Integrated with CLI template selection (Task 005)
- Used by conversion orchestration (Task 004)

**Constraints:**
- A4 paper size only (no Letter or custom page sizes)
- Fixed templates with no built-in customization variables
- Font availability depends on system installation (fallbacks provided)
- Templates assume specific Markdown structure (H1 for name, H2 for sections)
- CSS features limited to WeasyPrint's supported subset

**Design Constraints:**
- Professional template optimized for 2-3 page CVs (compact spacing)
- Modern template uses more whitespace (may be longer for same content)
- Minimal template has largest margins (longest output for same content)
- Page numbering differences may affect multi-page document expectations

## Task Traceability

This feature is implemented by the following tasks:
- **Task 006**: Professional CV Style Template (`specs/tasks/006-task-professional-style-template.md`) - Professional/corporate CSS template
- **Task 007**: Modern CV Style Template (`specs/tasks/007-task-modern-style-template.md`) - Modern/contemporary CSS template
- **Task 008**: Minimal CV Style Template (`specs/tasks/008-task-minimal-style-template.md`) - Minimal/academic CSS template

## Implementation Status

**Status**: ✅ Complete

**Complete:**
- All three style templates fully implemented with distinct aesthetics
- Professional template with Microsoft blue branding and compact layout
- Modern template with bold typography and contemporary design
- Minimal template with serif fonts and elegant simplicity
- A4 page size and print optimization in all templates
- Page numbering (varied by template appropriateness)
- Complete typography hierarchy support (H1-H4, paragraphs, lists)
- Code block, table, and blockquote styling in all templates
- Orphan/widow control for professional page breaks
- Print-ready @page rules with proper margins

**Strengths:**
- Three distinct, well-differentiated templates for different use cases
- Professional quality styling suitable for real-world job applications
- Print optimization with appropriate page breaks and margins
- Consistent branding within each template
- Comprehensive support for all Markdown elements
- Thoughtful typography choices matching target audiences

**Template Differentiation:**
- ✅ Clear target audience for each template
- ✅ Distinct visual aesthetics (traditional/modern/minimal)
- ✅ Appropriate font choices (sans-serif/modern-sans/serif)
- ✅ Different page numbering approaches (detailed/simple/none)
- ✅ Varied spacing philosophies (compact/balanced/generous)

**Testing:**
- ⚠️ **NO TESTS**: Zero test coverage for CSS templates
- ⚠️ **NO VALIDATION**: No visual regression tests for PDF output
- ⚠️ **NO VALIDATION**: No automated rendering tests
- ⚠️ **NO VALIDATION**: No comparison tests between templates
- ⚠️ **NO VALIDATION**: No validation that all Markdown elements render correctly
- ⚠️ **NO VALIDATION**: No print quality verification
- ⚠️ **NO VALIDATION**: No font fallback testing

**Recommendations:**
- Add visual regression tests comparing rendered PDFs to baselines
- Add tests validating all Markdown elements render in each template
- Add print preview testing for common printers
- Add font fallback testing when primary fonts unavailable
- Consider adding CSS variables for basic customization (colors, fonts)
- Consider adding more page size options (US Letter, custom sizes)
- Consider adding template variants (with/without page numbers, different color schemes)
- Add documentation showing visual examples of each template
- Consider adding template preview command (HTML output for quick preview)
- Add validation that fonts specified in CSS are available or have good fallbacks
