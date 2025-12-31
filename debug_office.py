import win32com.client
import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_word_com():
    print("🧪 Testing Word COM Automation...")
    
    try:
        # 1. Open Word
        print("   Attempting to dispatch Word.Application...")
        try:
            word = win32com.client.GetActiveObject("Word.Application")
            print("   ✅ Attached to existing Word instance")
        except:
            word = win32com.client.Dispatch("Word.Application")
            print("   ✅ Created new Word instance")
            
        word.Visible = True
        print("   ✅ Word is visible")
        
        doc = word.Documents.Add()
        print("   ✅ Added new document")
        
        word.Activate()
        print("   ✅ Activated Word")
        
        # 2. Write Text
        print("   Attempting to write text...")
        word.Selection.TypeText("Hello from Debug Script!")
        word.Selection.TypeParagraph()
        print("   ✅ Text written successfully")
        
    except Exception as e:
        print(f"   ❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_word_com()
