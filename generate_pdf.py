#!/usr/bin/env python3
"""
Generate PDF report from markdown using markdown2 and weasyprint
"""

import subprocess
import sys

def generate_pdf():
    """Convert markdown report to PDF"""
    
    # Check dependencies
    try:
        import markdown2
        import weasyprint
    except ImportError:
        print("Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "markdown2", "weasyprint"])
    
    # Read markdown
    with open("Deep_Learning_Final_Report.md", "r") as f:
        md_content = f.read()
    
    # Convert to HTML
    import markdown2
    html_content = markdown2.markdown(
        md_content,
        extras=["tables", "fenced-code-blocks"]
    )
    
    # Wrap in HTML template with CSS
    html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Final Project Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 9in;
            margin: 0.5in;
            padding: 0;
        }}
        h1 {{
            color: #1f4788;
            border-bottom: 3px solid #1f4788;
            padding-bottom: 0.3in;
            margin-top: 0.3in;
            font-size: 28pt;
        }}
        h2 {{
            color: #2d5aa0;
            margin-top: 0.25in;
            font-size: 16pt;
            border-left: 4px solid #2d5aa0;
            padding-left: 0.15in;
        }}
        h3 {{
            color: #3d6ab5;
            margin-top: 0.2in;
            font-size: 14pt;
        }}
        table {{
            border-collapse: collapse;
            margin: 0.2in 0;
            font-size: 10pt;
        }}
        table, th, td {{
            border: 1px solid #ddd;
            padding: 0.1in;
        }}
        th {{
            background-color: #2d5aa0;
            color: white;
            font-weight: bold;
        }}
        tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        code {{
            background-color: #f4f4f4;
            padding: 0.05in 0.1in;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }}
        pre {{
            background-color: #f4f4f4;
            padding: 0.2in;
            border-radius: 4px;
            overflow-x: auto;
            font-size: 9pt;
        }}
        p {{
            margin: 0.1in 0;
            text-align: justify;
        }}
        ul, ol {{
            margin: 0.1in 0;
            padding-left: 0.3in;
        }}
        li {{
            margin: 0.05in 0;
        }}
        .math {{
            font-style: italic;
        }}
        @page {{
            size: letter;
            margin: 0.5in;
            @bottom-center {{
                content: "Page " counter(page);
            }}
        }}
        @media print {{
            body {{
                margin: 0;
                padding: 0;
            }}
        }}
    </style>
</head>
<body>
{html_content}
</body>
</html>
"""
    
    # Generate PDF
    from weasyprint import HTML, CSS
    HTML(string=html_template).write_pdf("Deep_Learning_Final_Report.pdf")
    print("✓ PDF generated: Deep_Learning_Final_Report.pdf")

if __name__ == "__main__":
    generate_pdf()
