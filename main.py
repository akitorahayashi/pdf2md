import os
from markitdown import MarkItDown

def main():
    # Define input and output directories
    input_folder = "input/pdf/"
    output_folder = "output/md/"

    # Initialize MarkItDown instance
    md = MarkItDown()

    # Retrieve PDF files from the input directory
    # Checks for both .pdf and .PDF extensions
    pdf_files = [
        f for f in os.listdir(input_folder) 
        if f.lower().endswith('.pdf')
    ]

    for pdf_file in pdf_files:
        # Construct full file paths
        pdf_path = os.path.join(input_folder, pdf_file)
        
        # Create output filename with .md extension
        md_filename = os.path.splitext(pdf_file)[0] + '.md'
        md_path = os.path.join(output_folder, md_filename)
        
        # Convert PDF to Markdown content
        result = md.convert(pdf_path)
        
        # Write the content to the output file
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(result.text_content)
        
        print(f'{pdf_file} has been converted to {md_filename}.')

    print('Conversion completed.')


if __name__ == "__main__":
    main()
