"""
▶️ Code Executor Service
Execute generated Python/JavaScript code safely.
"""

import logging
import subprocess
import tempfile
from pathlib import Path
from typing import Optional, Dict
import sys

logger = logging.getLogger(__name__)


class CodeExecutor:
    """Execute generated code safely."""
    
    def __init__(self):
        """Initialize code executor."""
        logger.info("▶️ Initializing Code Executor...")
        
        self.temp_dir = Path(tempfile.gettempdir()) / "jarvis_code"
        self.temp_dir.mkdir(exist_ok=True)
        
        logger.info("✅ Code Executor initialized")
    
    def execute_python(self, code: str, timeout: int = 30) -> Dict[str, any]:
        """
        Execute Python code.
        
        Args:
            code: Python code to execute
            timeout: Execution timeout in seconds
            
        Returns:
            Dictionary with output, error, success
        """
        try:
            logger.info(f"▶️ Executing Python code ({len(code)} chars)...")
            
            # Create temporary file
            temp_file = self.temp_dir / "temp_script.py"
            temp_file.write_text(code, encoding='utf-8')
            
            # Execute
            result = subprocess.run(
                [sys.executable, str(temp_file)],
                capture_output=True,
                text=True,
                timeout=timeout
            )
            
            output = result.stdout
            error = result.stderr
            success = result.returncode == 0
            
            logger.info(f"✅ Code executed. Success: {success}")
            
            # Clean up
            try:
                temp_file.unlink()
            except:
                pass
            
            return {
                'output': output,
                'error': error,
                'success': success,
                'return_code': result.returncode
            }
            
        except subprocess.TimeoutExpired:
            logger.error("Code execution timeout")
            return {
                'output': '',
                'error': 'Execution timeout',
                'success': False,
                'return_code': -1
            }
        except Exception as e:
            logger.error(f"Code execution failed: {e}")
            return {
                'output': '',
                'error': str(e),
                'success': False,
                'return_code': -1
            }
    
    def execute_javascript(self, code: str) -> Dict[str, any]:
        """Execute JavaScript code using Node.js."""
        try:
            logger.info(f"▶️ Executing JavaScript code ({len(code)} chars)...")
            
            # Create temporary file
            temp_file = self.temp_dir / "temp_script.js"
            temp_file.write_text(code, encoding='utf-8')
            
            # Execute with Node.js
            result = subprocess.run(
                ['node', str(temp_file)],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            output = result.stdout
            error = result.stderr
            success = result.returncode == 0
            
            logger.info(f"✅ JavaScript executed. Success: {success}")
            
            # Clean up
            try:
                temp_file.unlink()
            except:
                pass
            
            return {
                'output': output,
                'error': error,
                'success': success,
                'return_code': result.returncode
            }
            
        except FileNotFoundError:
            return {
                'output': '',
                'error': 'Node.js not installed',
                'success': False,
                'return_code': -1
            }
        except Exception as e:
            logger.error(f"JavaScript execution failed: {e}")
            return {
                'output': '',
                'error': str(e),
                'success': False,
                'return_code': -1
            }
    
    def save_and_execute(self, code: str, filename: str, language: str = "python") -> Dict:
        """
        Save code to file and execute.
        
        Args:
            code: Code to save and run
            filename: Filename to save as
            language: Programming language
            
        Returns:
            Execution result
        """
        try:
            logger.info(f"💾 Saving and executing: {filename}")
            
            # Save to user directory
            save_path = Path.home() / "Documents" / "JARVIS Code" / filename
            save_path.parent.mkdir(parents=True, exist_ok=True)
            save_path.write_text(code, encoding='utf-8')
            
            logger.info(f"✅ Code saved to: {save_path}")
            
            # Execute based on language
            if language.lower() == "python":
                result = self.execute_python(code)
            elif language.lower() in ["javascript", "js"]:
                result = self.execute_javascript(code)
            else:
                result = {
                    'output': '',
                    'error': f'Unsupported language: {language}',
                    'success': False
                }
            
            result['filepath'] = str(save_path)
            return result
            
        except Exception as e:
            logger.error(f"Save and execute failed: {e}")
            return {
                'output': '',
                'error': str(e),
                'success': False
            }


# Singleton
_code_executor = None

def get_code_executor():
    """Get singleton instance."""
    global _code_executor
    if _code_executor is None:
        _code_executor = CodeExecutor()
    return _code_executor
