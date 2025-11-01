# 📄 Markdown to PDF Converter

A modern, high-quality Python tool for converting Markdown files to professionally formatted PDFs. Optimized for CVs, resumes, and professional documents with compact, print-ready layouts.

## ✨ Features

- **High-Quality Output**: Uses WeasyPrint for pixel-perfect PDF rendering
- **Professional Styling**: Multiple CSS templates optimized for CVs
- **Compact Layout**: Optimized font sizes and spacing to fit 2-3 pages
- **Modern Typography**: Beautiful fonts and balanced spacing
- **Smart Formatting**: Proper page breaks, headers, and layout
- **Easy Customization**: Simple CSS-based styling system
- **Command-Line Interface**: Flexible CLI with multiple options
- **Fast Package Management**: Built for `uv` - the modern Python package manager

## 🚀 Quick Start

### 1. Install System Dependencies

**macOS:**
```bash
# Install system dependencies required for WeasyPrint
brew install cairo pango gdk-pixbuf libffi
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-pip python3-cffi python3-brotli libpango-1.0-0 libpangoft2-1.0-0 libharfbuzz-subset0
```

**Windows:**
WeasyPrint on Windows requires GTK3. Follow the [official guide](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#windows).

### 2. Install uv Package Manager

**macOS:**
```bash
brew install uv
```

**Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**
```bash
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 3. Install Python Dependencies

```bash
cd /path/to/md2pdf
uv pip install -r requirements.txt
```

Or use the faster `uv run` command which auto-installs dependencies:

### 2. Basic Usage

Using `uv run` (recommended - auto-installs dependencies):
```bash
# Convert with default settings (professional style)
uv run md2pdf.py input/cv.md

# Specify output file
uv run md2pdf.py input/cv.md -o output/Sasa_Juratovic_CV.pdf

# Use different style template
uv run md2pdf.py input/cv.md --style modern

# Use custom CSS
uv run md2pdf.py input/cv.md --css my_custom_style.css
```

Using standard Python (after installing dependencies):
```bash
python md2pdf.py input/cv.md -o output/MyCV.pdf
```

## 🎨 Style Templates

### Professional (Default)
- Clean, executive-style design
- Microsoft blue accents
- Optimized for corporate CVs
- **Best for**: Traditional industries, senior positions

### Modern
- Bold typography
- Contemporary layout
- Black accents with modern fonts
- **Best for**: Tech roles, creative positions

### Minimal
- Ultra-clean serif typography
- Content-focused design
- Classic elegance
- **Best for**: Academic CVs, minimalist preference

## 📁 Project Structure

```
md2pdf/
├── md2pdf.py              # Main conversion script
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── input/                # Place your markdown files here
│   └── cv.md            # Example CV
├── output/               # Generated PDFs appear here
└── styles/               # CSS style templates
    ├── cv_professional.css
    ├── cv_modern.css
    └── cv_minimal.css
```

## 🛠️ Command-Line Options

```bash
# Using uv run (recommended)
uv run md2pdf.py [INPUT_FILE] [OPTIONS]

# Or with Python directly
python md2pdf.py [INPUT_FILE] [OPTIONS]

Arguments:
  INPUT_FILE              Path to input markdown file (required)

Options:
  -o, --output PATH      Output PDF file path
  -s, --style TEMPLATE   Style template: professional|modern|minimal
  -c, --css PATH         Custom CSS file path
  --help                 Show help message
```

## 📝 Examples

### Convert CV with professional style
```bash
python md2pdf.py input/cv.md -o output/CV_Professional.pdf
```

### Create modern-styled resume
```bash
python md2pdf.py input/resume.md --style modern -o output/Resume_Modern.pdf
```

### Use your own custom styling
```bash
python md2pdf.py input/document.md --css my_style.css -o output/Custom.pdf
```

## 🎯 Tips for Best Results

1. **Use proper Markdown structure**: Clear hierarchy with `#`, `##`, `###`
2. **Section breaks**: Use `---` for horizontal rules between sections
3. **Formatting**: Use `**bold**` and `*italic*` appropriately
4. **Lists**: Bullet points render beautifully in all templates
5. **Contact info**: Place right after your name/title for optimal styling
6. **Length**: The professional template is optimized for 2-3 page CVs
7. **Consistency**: Avoid mixing too many formatting styles

## 🔧 Customization

### Professional Template Specifications

The default professional template uses:
- **Body text**: 9.5pt
- **Your name (H1)**: 20pt
- **Section headers (H2)**: 11pt
- **Job titles (H3)**: 10pt
- **Line height**: 1.5
- **Page margins**: 1.2cm top/bottom, 1.8cm left/right
- **Accent color**: Microsoft blue (#0078d4)

### Creating Custom Styles

1. Copy an existing CSS template from `styles/`
2. Modify colors, fonts, spacing as needed
3. Use with `--css` flag:
   ```bash
   uv run md2pdf.py input/cv.md --css my_custom.css
   ```

### Key CSS Variables to Customize

- **Colors**: Change `#0078d4` (Microsoft blue) to your brand color
- **Fonts**: Modify `font-family` in body styles (default: Segoe UI)
- **Font sizes**: Adjust `font-size` values in body, h1, h2, h3
- **Spacing**: Adjust margins and padding throughout
- **Page size**: Modify `@page { size: A4; }` for different formats (Letter, Legal, etc.)
- **Line height**: Change `line-height` for tighter/looser text

## 📦 Dependencies

This project uses modern Python tooling:

- **uv**: Fast Python package manager (recommended)
- **markdown2**: Advanced Markdown parsing with extensions
- **weasyprint**: High-quality PDF rendering engine
- **click**: Modern command-line interface framework
- **Pygments**: Syntax highlighting for code blocks

System dependencies (handled by WeasyPrint):
- Cairo, Pango, GDK-Pixbuf (graphics libraries)

## 🐛 Troubleshooting

### WeasyPrint Installation Issues
If you encounter errors installing WeasyPrint:
- **macOS**: Ensure Homebrew is updated: `brew update`
- **Linux**: Install all system dependencies listed above
- **Windows**: Follow the [official Windows guide](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#windows)

### PDF Generation Errors
- Ensure input file is valid UTF-8 encoded Markdown
- Check that CSS file exists if using `--css` option
- Verify output directory is writable

### Font Issues
- Default fonts (Segoe UI, Arial) should work on all platforms
- For custom fonts, ensure they're installed system-wide

## 📄 License

This tool is provided as-is for personal and professional use.

## 🤝 Contributing

Feel free to customize and extend this tool for your needs. Common enhancements:
- Additional style templates
- Custom header/footer support
- Watermark functionality
- Batch conversion support
- Configuration file support (YAML/JSON)

## ⚡ Why uv?

This project uses [uv](https://github.com/astral-sh/uv) as the recommended package manager because:
- **10-100x faster** than pip for package installation
- **Better dependency resolution** and conflict detection
- **Compatible with pip** - uses the same requirements.txt format
- **Auto-installs dependencies** with `uv run` command
- **Modern tooling** for Python projects

You can still use regular `pip` if you prefer, but `uv` provides a significantly better experience.

## 📧 Questions?

For issues or questions, refer to:
- [WeasyPrint Documentation](https://doc.courtbouillon.org/weasyprint/)
- [Markdown2 Documentation](https://github.com/trentm/python-markdown2)

---

**Happy converting! 🎉**
