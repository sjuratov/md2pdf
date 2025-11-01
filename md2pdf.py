#!/usr/bin/env python3
"""
Modern Markdown to PDF Converter
Optimized for professional CV/Resume conversion with high-quality output
"""

import click
import markdown2
from weasyprint import HTML, CSS
from pathlib import Path
import sys
from datetime import datetime


class MarkdownToPDFConverter:
    """Convert Markdown files to professionally styled PDFs"""
    
    def __init__(self, style_template: str = "professional"):
        self.style_template = style_template
        self.base_dir = Path(__file__).parent
        
    def read_markdown(self, input_path: Path) -> str:
        """Read markdown file with error handling"""
        try:
            return input_path.read_text(encoding='utf-8')
        except Exception as e:
            raise click.ClickException(f"Error reading markdown file: {e}")
    
    def read_css(self, css_path: Path) -> str:
        """Read CSS file with error handling"""
        try:
            return css_path.read_text(encoding='utf-8')
        except Exception as e:
            raise click.ClickException(f"Error reading CSS file: {e}")
    
    def markdown_to_html(self, markdown_text: str) -> str:
        """Convert markdown to HTML with extras"""
        extras = [
            'fenced-code-blocks',
            'tables',
            'break-on-newline',
            'header-ids',
            'footnotes',
            'smarty-pants'  # Smart quotes and dashes
        ]
        
        html_body = markdown2.markdown(markdown_text, extras=extras)
        
        # Wrap in proper HTML structure
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CV - Professional Document</title>
</head>
<body>
    {html_body}
</body>
</html>"""
        return html
    
    def generate_pdf(self, html_content: str, css_content: str, output_path: Path):
        """Generate PDF from HTML and CSS"""
        try:
            # Create HTML object
            html_obj = HTML(string=html_content)
            
            # Create CSS object
            css_obj = CSS(string=css_content)
            
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Generate PDF
            html_obj.write_pdf(output_path, stylesheets=[css_obj])
            
        except Exception as e:
            raise click.ClickException(f"Error generating PDF: {e}")
    
    def convert(self, input_path: Path, output_path: Path, css_path: Path = None):
        """Main conversion method"""
        
        # Read markdown
        click.echo(f"📖 Reading markdown from: {input_path}")
        markdown_text = self.read_markdown(input_path)
        
        # Convert to HTML
        click.echo("🔄 Converting markdown to HTML...")
        html_content = self.markdown_to_html(markdown_text)
        
        # Read CSS
        if css_path is None:
            css_path = self.base_dir / f"styles/cv_{self.style_template}.css"
        
        click.echo(f"🎨 Applying styles from: {css_path}")
        css_content = self.read_css(css_path)
        
        # Generate PDF
        click.echo(f"📄 Generating PDF: {output_path}")
        self.generate_pdf(html_content, css_content, output_path)
        
        click.echo(f"✅ PDF successfully created: {output_path}")
        click.echo(f"📊 File size: {output_path.stat().st_size / 1024:.2f} KB")


@click.command()
@click.argument('input_file', type=click.Path(exists=True, path_type=Path))
@click.option('-o', '--output', 'output_file', type=click.Path(path_type=Path),
              help='Output PDF file path (default: output/document.pdf)')
@click.option('-s', '--style', 'style', 
              type=click.Choice(['professional', 'modern', 'minimal'], case_sensitive=False),
              default='professional',
              help='Style template to use (default: professional)')
@click.option('-c', '--css', 'css_file', type=click.Path(exists=True, path_type=Path),
              help='Custom CSS file path')
def main(input_file: Path, output_file: Path, style: str, css_file: Path):
    """
    Convert Markdown files to professionally formatted PDFs.
    
    Example usage:
    
        python md2pdf.py input/cv.md
        
        python md2pdf.py input/cv.md -o output/my_cv.pdf
        
        python md2pdf.py input/cv.md --style modern
        
        python md2pdf.py input/cv.md --css custom_style.css
    """
    
    # Set default output path if not specified
    if output_file is None:
        output_file = Path('output') / f"{input_file.stem}.pdf"
    
    # Create converter
    converter = MarkdownToPDFConverter(style_template=style)
    
    # Convert
    try:
        converter.convert(input_file, output_file, css_file)
    except click.ClickException as e:
        click.echo(f"❌ {e}", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"❌ Unexpected error: {e}", err=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
