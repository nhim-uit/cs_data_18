from openpyxl import Workbook, load_workbook
import re
from docx import Document
import os

class CoverLetterProcessor:
    def __init__(self, folder_path, excel_file):
        """Initialize with folder path and Excel file name."""
        self.folder_path = folder_path
        self.excel_file = excel_file
        self.patterns = {
            "Họ và tên": r"Họ và tên: (.*?)\s+Nam/Nữ",
            "Giới tính": r"Nam/Nữ: (.*?)$",
            "Ngày sinh": r"Sinh ngày: (.*?)\s+Nơi sinh",
            "Nơi sinh": r"Nơi sinh: (.*?)$",
            "Nguyên quán": r"Nguyên quán: (.*?)$",
            "Hộ khẩu": r"Nơi đăng ký hộ khẩu thường trú: (.*?)$",
            "Chỗ ở hiện nay": r"Chỗ ở hiện nay: (.*?)$",
            "Điện thoại": r"Điện thoại liên hệ: (.*?)$",
            "Dân tộc": r"Dân tộc: (.*?)\s+Tôn giáo",
            "CCCD/CMND": r"Số CCCD/CMND: (.*?)\s+Cấp ngày",
            "Ngày cấp": r"Cấp ngày: (.*?)\s+Nơi cấp",
            "Nơi cấp": r"Nơi cấp: (.*?)$",
            "Trình độ văn hóa": r"Trình độ văn hóa: (.*?)$",
            "Sở trường": r"Sở trường: (.*?)$"
        }
        self.headers = [
            "Họ và tên", "Giới tính", "Ngày sinh", "Nơi sinh", "Nguyên quán",
            "Hộ khẩu", "Chỗ ở hiện nay", "Điện thoại", "Dân tộc", "CCCD/CMND",
            "Ngày cấp", "Nơi cấp", "Trình độ văn hóa", "Sở trường"
        ]
        self.wb = None
        self.ws = None

    def initialize_excel(self):
        """Initialize or load the Excel workbook."""
        if os.path.exists(self.excel_file):
            self.wb = load_workbook(self.excel_file)        
            self.ws = self.wb.active
        else:
            self.wb = Workbook()
            self.ws = self.wb.active
            self.ws.title = "Information"
            self.ws.append(self.headers)



    def read_docx(self, file_path):
        """Read text from a .docx file."""
        doc = Document(file_path)
        text = ""
        
        for p in doc.paragraphs:
            text += p.text + "\n"
        return text

    def extract_info(self, text):
        """Extract information from text using regex patterns."""
        
        info = {}

        
        for key, pattern in self.patterns.items():
            match = re.search(pattern, text, re.MULTILINE)
   
            if match:
                info[key] = match.group(1).strip()
                
        return info
        


    def process_documents(self):
        """Process all .docx files in the folder and save to Excel."""
        self.initialize_excel()
        
        # list all cv in folder cover_letters
        doc_files = os.listdir(self.folder_path)
   
        
        # loop on each file in list doc_files
        for file_name in doc_files:
            # establish connection, point to processed file
            file_path = os.path.join(self.folder_path, file_name)
            
            document_text = self.read_docx(file_path)
          
            
            data = self.extract_info(document_text) # dictionary
            
            values = [] 
            
            for header in self.headers:
                value = data.get(header)
                values.append(value)
            
            self.ws.append(values)
        self.wb.save(self.excel_file)
        
        print("Process run successfully!!!")
        
        
if __name__ == "__main__":
    folder_path = "./cover_letters"
    excel_file = "so_yeu_ly_lich.xlsx"
    
    cv = CoverLetterProcessor(folder_path, excel_file)
    cv.process_documents()