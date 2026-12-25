import os
import zipfile

def package_overleaf_zip():
    zip_filename = 'Mossy_Rapport_LaTeX_Overleaf.zip'
    source_dir = 'latex_report'
    
    # Files needed for Overleaf compilation
    allowed_extensions = {'.tex', '.png', '.jpg', '.jpeg', '.pdf', '.bib', '.cls', '.sty'}
    
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source_dir):
            for file in files:
                ext = os.path.splitext(file)[1].lower()
                # Include tex, images, and keep main.pdf as compiled reference
                if ext in allowed_extensions and not file.endswith('.aux') and not file.endswith('.log') and not file.endswith('.out') and not file.endswith('.toc') and not file.endswith('.lof') and not file.endswith('.lot'):
                    file_path = os.path.join(root, file)
                    rel_path = os.path.relpath(file_path, source_dir)
                    zipf.write(file_path, rel_path)
                    print(f"Added to ZIP: {rel_path}")

    print(f"\nSuccessfully created {zip_filename} ({os.path.getsize(zip_filename)} bytes)")

if __name__ == '__main__':
    package_overleaf_zip()
