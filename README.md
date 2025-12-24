# pdf2md

## Project Objective

This project converts PDF files to Markdown format using Microsoft MarkItDown. It processes all PDF files in the `input/pdf/` directory and outputs the converted Markdown files to the `output/md/` directory.

## Quick Start

1. Ensure you have `uv` installed. If not, install it from [https://github.com/astral-sh/uv](https://github.com/astral-sh/uv).

2. Clone or navigate to the project directory.

3. Install dependencies:
   ```
   uv sync
   ```

4. Place your PDF files in the `input/pdf/` directory.

5. Run the conversion:
   ```
   uv run python main.py
   ```

The converted Markdown files will be saved in the `output/md/` directory.

## Project Structure

```
.
├── input/
│   └── pdf/           # Place PDF files here for conversion
├── output/
│   └── md/            # Converted Markdown files will appear here
├── main.py            # Main script for PDF to Markdown conversion
├── pyproject.toml     # Project configuration and dependencies
└── README.md          # This file
```

## Usage and Configuration

- **Input Directory**: `input/pdf/` - Add your `.pdf` files here.
- **Output Directory**: `output/md/` - Converted `.md` files will be generated here.
- **Supported Formats**: The script handles both `.pdf` and `.PDF` extensions.
- **Dependencies**: The project uses `markitdown` for conversion. Ensure it's installed via `uv sync`.

No additional configuration is required. The script automatically detects and processes all PDF files in the input directory.

## Development

### Running Tests

Currently, there are no automated tests. To verify functionality:
1. Place a sample PDF in `input/pdf/`.
2. Run `uv run python main.py`.
3. Check that a corresponding `.md` file appears in `output/md/`.

### Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Test locally.
5. Submit a pull request.

Ensure all changes maintain the simple, clear processing flow.