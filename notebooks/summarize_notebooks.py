import json
import os
import sys

def summarize_notebook(filepath):
    print("=" * 60)
    print(f"Summary for: {os.path.basename(filepath)}")
    print("=" * 60)
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            nb = json.load(f)
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return

    cells = nb.get('cells', [])
    print(f"Total cells: {len(cells)}")
    
    markdown_count = 0
    code_count = 0
    
    for idx, cell in enumerate(cells):
        cell_type = cell.get('cell_type')
        source = "".join(cell.get('source', []))
        
        if cell_type == 'markdown':
            markdown_count += 1
            # print only headers or short descriptions
            lines = source.split('\n')
            headers = [line for line in lines if line.strip().startswith('#')]
            if headers:
                for h in headers:
                    print(f"Cell {idx} (Markdown Header): {h}")
            elif len(source.strip()) > 0:
                # print first line
                first_line = lines[0].strip()
                if len(first_line) > 80:
                    first_line = first_line[:77] + "..."
                print(f"Cell {idx} (Markdown): {first_line}")
        elif cell_type == 'code':
            code_count += 1
            # print a summary of the code
            lines = [l.strip() for l in source.split('\n') if l.strip()]
            imports = [l for l in lines if l.startswith('import ') or l.startswith('from ')]
            functions = [l for l in lines if l.startswith('def ')]
            classes = [l for l in lines if l.startswith('class ')]
            print(f"Cell {idx} (Code):")
            if imports:
                print(f"  Imports: {', '.join(imports)}")
            if classes:
                print(f"  Classes: {', '.join(classes)}")
            if functions:
                print(f"  Functions: {', '.join(functions)}")
            # show first 2 non-comment, non-empty lines of code
            code_lines = [l for l in lines if not l.startswith('#')]
            if code_lines:
                print(f"  Snippet: {'; '.join(code_lines[:3])}")
                
    print(f"\nSummary stats: {markdown_count} markdown cells, {code_count} code cells.\n")

if __name__ == '__main__':
    notebooks_dir = r"c:\Users\Victus\OneDrive\Documents\CODES\SUMMER_PROJECT\notebooks"
    summarize_notebook(os.path.join(notebooks_dir, "01_dataset_analysis.ipynb"))
    summarize_notebook(os.path.join(notebooks_dir, "02_data_preprocessing.ipynb"))
