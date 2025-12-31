"""
📄 Office Automation Service
Controls Microsoft Word and Excel using COM (Component Object Model)
"""

import logging
import time
import win32com.client
from typing import Optional

logger = logging.getLogger(__name__)

class OfficeAutomation:
    """
    Controls Microsoft Office applications
    """
    
    def __init__(self):
        self.word_app = None
        self.excel_app = None
        
    # --- Word ---
    
    def open_word(self):
        """Open Word and create new document"""
        try:
            # Try to get existing instance first, otherwise create new
            try:
                self.word_app = win32com.client.GetActiveObject("Word.Application")
            except Exception:
                self.word_app = win32com.client.Dispatch("Word.Application")
            
            self.word_app.Visible = True
            doc = self.word_app.Documents.Add()
            
            # Bring to front (hacky but needed)
            self.word_app.Activate()
            
            logger.info("📄 Opened Word")
            return self.word_app, doc
        except Exception as e:
            logger.error(f"Failed to open Word: {e}")
            return None, None

    def write_in_word(self, text: str):
        """Write text to active Word document"""
        try:
            word = self.word_app
            
            # If no stored instance, try to get active one
            if not word:
                try:
                    word = win32com.client.GetActiveObject("Word.Application")
                except Exception:
                    pass
            
            if not word:
                logger.error("Could not connect to active Word instance")
                return False

            word.Selection.TypeText(text)
            word.Selection.TypeParagraph()
            logger.info(f"📄 Wrote to Word: {text[:20]}...")
            return True
        except Exception as e:
            logger.error(f"Failed to write in Word: {e}")
            # Reset stored instance if it failed
            self.word_app = None
            return False

    # --- Excel ---
    
    def open_excel(self):
        """Open Excel and create new workbook"""
        try:
            excel = win32com.client.Dispatch("Excel.Application")
            excel.Visible = True
            wb = excel.Workbooks.Add()
            logger.info("📊 Opened Excel")
            return excel, wb
        except Exception as e:
            logger.error(f"Failed to open Excel: {e}")
            return None, None

    def write_in_excel(self, text: str, cell: str = "A1"):
        """Write text to specific cell in active Excel sheet"""
        try:
            excel = win32com.client.GetActiveObject("Excel.Application")
            sheet = excel.ActiveSheet
            sheet.Range(cell).Value = text
            logger.info(f"📊 Wrote to Excel {cell}: {text}")
            return True
        except Exception as e:
            logger.error(f"Failed to write in Excel: {e}")
            return False

if __name__ == "__main__":
    # Test
    logging.basicConfig(level=logging.INFO)
    office = OfficeAutomation()
    
    print("Testing Word in 3 seconds...")
    time.sleep(3)
    
    office.open_word()
    time.sleep(1)
    office.write_in_word("Hello from JARVIS!")
