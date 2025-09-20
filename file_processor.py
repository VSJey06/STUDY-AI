import os
import pdfplumber

class FileProcessor:
    def __init__(self):
        self.supported_formats = ['.txt', '.pdf', '.docx', '.doc', '.pptx', '.ppt', '.xlsx', '.xls', '.csv', '.jpg', '.jpeg', '.png']
    
    def extract_text(self, file_path):
        file_ext = os.path.splitext(file_path)[1].lower()
        
        try:
            if file_ext == '.txt':
                return self._extract_from_txt(file_path)
            elif file_ext == '.pdf':
                return self._extract_from_pdf(file_path)
            else:
                return f"Unsupported file type: {file_ext}. Please use .txt or .pdf files for now."
        except Exception as e:
            return f"Error processing file: {str(e)}"
    
    def _extract_from_txt(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='latin-1') as file:
                    return file.read()
            except:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                    return file.read()
    
    def _extract_from_pdf(self, file_path):
        text = ""
        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    try:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
                    except:
                        continue
            return text if text.strip() else "Could not extract text from PDF. The file might be scanned or encrypted."
        except Exception as e:
            return f"PDF processing error: {str(e)}"

# For future expansion with other file types, you can add methods here