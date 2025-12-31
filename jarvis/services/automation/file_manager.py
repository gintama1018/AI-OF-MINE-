"""
📁 JARVIS File Management System
Organize, search, backup, cleanup files
"""

import os
import shutil
import time
from pathlib import Path
from typing import List, Dict, Optional, Callable
from datetime import datetime, timedelta
import hashlib
import json


class FileManager:
    """
    Intelligent file management system
    
    Features:
    - Find files by name, extension, date
    - Organize files by type/date
    - Duplicate detection
    - Automatic cleanup
    - Backup management
    - File statistics
    """
    
    def __init__(self, base_path: Optional[str] = None):
        """
        Initialize file manager
        
        Args:
            base_path: Base directory for operations
        """
        self.base_path = base_path or os.path.expanduser("~")
        
        # Common directories
        self.downloads = os.path.join(os.path.expanduser("~"), "Downloads")
        self.documents = os.path.join(os.path.expanduser("~"), "Documents")
        self.desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        self.pictures = os.path.join(os.path.expanduser("~"), "Pictures")
        
        # File type categories
        self.file_categories = {
            "images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
            "videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
            "audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
            "documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"],
            "spreadsheets": [".xls", ".xlsx", ".csv", ".ods"],
            "presentations": [".ppt", ".pptx", ".odp"],
            "archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
            "code": [".py", ".js", ".ts", ".java", ".cpp", ".c", ".html", ".css"],
            "executables": [".exe", ".msi", ".bat", ".cmd", ".sh"]
        }
        
        print("📁 File Manager initialized")
    
    def find_files(
        self,
        directory: str,
        pattern: str = "*",
        extension: Optional[str] = None,
        recursive: bool = True
    ) -> List[str]:
        """
        Find files matching pattern
        
        Args:
            directory: Directory to search
            pattern: Filename pattern (supports wildcards)
            extension: File extension filter
            recursive: Search subdirectories
        
        Returns:
            List of file paths
        """
        print(f"🔍 Searching for files in: {directory}")
        
        path = Path(directory)
        
        if not path.exists():
            print(f"❌ Directory not found: {directory}")
            return []
        
        files = []
        
        try:
            # Build search pattern
            if extension:
                search_pattern = f"**/*{extension}" if recursive else f"*{extension}"
            else:
                search_pattern = f"**/{pattern}" if recursive else pattern
            
            # Find matching files
            for file_path in path.glob(search_pattern):
                if file_path.is_file():
                    files.append(str(file_path))
            
            print(f"✅ Found {len(files)} files")
            return files
            
        except Exception as e:
            print(f"❌ Search failed: {e}")
            return []
    
    def get_file_info(self, filepath: str) -> Optional[Dict]:
        """
        Get detailed file information
        
        Args:
            filepath: Path to file
        
        Returns:
            File info dictionary
        """
        try:
            path = Path(filepath)
            
            if not path.exists():
                return None
            
            stat = path.stat()
            
            info = {
                "name": path.name,
                "path": str(path.absolute()),
                "size": stat.st_size,
                "size_mb": round(stat.st_size / (1024 * 1024), 2),
                "extension": path.suffix,
                "created": datetime.fromtimestamp(stat.st_ctime),
                "modified": datetime.fromtimestamp(stat.st_mtime),
                "accessed": datetime.fromtimestamp(stat.st_atime),
                "is_file": path.is_file(),
                "is_dir": path.is_dir()
            }
            
            return info
            
        except Exception as e:
            print(f"❌ Failed to get file info: {e}")
            return None
    
    def organize_by_type(self, source_dir: str, target_dir: Optional[str] = None) -> int:
        """
        Organize files into folders by type
        
        Args:
            source_dir: Source directory
            target_dir: Target directory (None = organize in place)
        
        Returns:
            Number of files organized
        """
        print(f"📂 Organizing files by type...")
        
        target = target_dir or source_dir
        organized_count = 0
        
        try:
            # Get all files
            files = self.find_files(source_dir, recursive=False)
            
            for file_path in files:
                path = Path(file_path)
                extension = path.suffix.lower()
                
                # Find category
                category = "others"
                for cat_name, extensions in self.file_categories.items():
                    if extension in extensions:
                        category = cat_name
                        break
                
                # Create category folder
                category_dir = os.path.join(target, category)
                os.makedirs(category_dir, exist_ok=True)
                
                # Move file
                dest_path = os.path.join(category_dir, path.name)
                
                # Handle duplicates
                counter = 1
                while os.path.exists(dest_path):
                    name_without_ext = path.stem
                    dest_path = os.path.join(
                        category_dir,
                        f"{name_without_ext}_{counter}{extension}"
                    )
                    counter += 1
                
                shutil.move(str(path), dest_path)
                organized_count += 1
            
            print(f"✅ Organized {organized_count} files")
            return organized_count
            
        except Exception as e:
            print(f"❌ Organization failed: {e}")
            return organized_count
    
    def organize_by_date(self, source_dir: str, target_dir: Optional[str] = None) -> int:
        """
        Organize files into folders by date
        
        Args:
            source_dir: Source directory
            target_dir: Target directory
        
        Returns:
            Number of files organized
        """
        print(f"📅 Organizing files by date...")
        
        target = target_dir or source_dir
        organized_count = 0
        
        try:
            files = self.find_files(source_dir, recursive=False)
            
            for file_path in files:
                path = Path(file_path)
                
                # Get modification date
                stat = path.stat()
                mod_date = datetime.fromtimestamp(stat.st_mtime)
                
                # Create date folder (YYYY/MM)
                date_dir = os.path.join(
                    target,
                    str(mod_date.year),
                    f"{mod_date.month:02d}"
                )
                os.makedirs(date_dir, exist_ok=True)
                
                # Move file
                dest_path = os.path.join(date_dir, path.name)
                
                # Handle duplicates
                counter = 1
                while os.path.exists(dest_path):
                    dest_path = os.path.join(
                        date_dir,
                        f"{path.stem}_{counter}{path.suffix}"
                    )
                    counter += 1
                
                shutil.move(str(path), dest_path)
                organized_count += 1
            
            print(f"✅ Organized {organized_count} files")
            return organized_count
            
        except Exception as e:
            print(f"❌ Organization failed: {e}")
            return organized_count
    
    def find_duplicates(self, directory: str) -> Dict[str, List[str]]:
        """
        Find duplicate files by content hash
        
        Args:
            directory: Directory to scan
        
        Returns:
            Dictionary mapping hash to file paths
        """
        print(f"🔍 Scanning for duplicates...")
        
        hash_map = {}
        duplicates = {}
        
        try:
            files = self.find_files(directory)
            
            for file_path in files:
                # Calculate MD5 hash
                hash_md5 = hashlib.md5()
                
                try:
                    with open(file_path, "rb") as f:
                        for chunk in iter(lambda: f.read(4096), b""):
                            hash_md5.update(chunk)
                    
                    file_hash = hash_md5.hexdigest()
                    
                    # Track duplicates
                    if file_hash in hash_map:
                        if file_hash not in duplicates:
                            duplicates[file_hash] = [hash_map[file_hash]]
                        duplicates[file_hash].append(file_path)
                    else:
                        hash_map[file_hash] = file_path
                        
                except Exception as e:
                    print(f"⚠️  Skipped {file_path}: {e}")
            
            print(f"✅ Found {len(duplicates)} sets of duplicates")
            return duplicates
            
        except Exception as e:
            print(f"❌ Duplicate scan failed: {e}")
            return {}
    
    def cleanup_old_files(
        self,
        directory: str,
        days_old: int = 30,
        dry_run: bool = True
    ) -> List[str]:
        """
        Delete files older than specified days
        
        Args:
            directory: Directory to clean
            days_old: Age threshold in days
            dry_run: If True, only list files (don't delete)
        
        Returns:
            List of deleted/would-be-deleted files
        """
        print(f"🗑️  Cleaning up files older than {days_old} days...")
        
        deleted = []
        cutoff_date = datetime.now() - timedelta(days=days_old)
        
        try:
            files = self.find_files(directory)
            
            for file_path in files:
                path = Path(file_path)
                stat = path.stat()
                mod_date = datetime.fromtimestamp(stat.st_mtime)
                
                if mod_date < cutoff_date:
                    if dry_run:
                        print(f"  Would delete: {file_path}")
                        deleted.append(file_path)
                    else:
                        path.unlink()
                        print(f"  Deleted: {file_path}")
                        deleted.append(file_path)
            
            if dry_run:
                print(f"✅ Would delete {len(deleted)} files (DRY RUN)")
            else:
                print(f"✅ Deleted {len(deleted)} files")
            
            return deleted
            
        except Exception as e:
            print(f"❌ Cleanup failed: {e}")
            return deleted
    
    def backup_directory(
        self,
        source_dir: str,
        backup_dir: str,
        compression: bool = False
    ) -> bool:
        """
        Backup directory
        
        Args:
            source_dir: Source directory
            backup_dir: Backup destination
            compression: Create compressed archive
        
        Returns:
            Success status
        """
        print(f"💾 Backing up: {source_dir}")
        
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            if compression:
                # Create zip archive
                backup_path = os.path.join(
                    backup_dir,
                    f"backup_{timestamp}"
                )
                shutil.make_archive(backup_path, 'zip', source_dir)
                print(f"✅ Backup created: {backup_path}.zip")
            else:
                # Copy directory
                backup_path = os.path.join(
                    backup_dir,
                    f"backup_{timestamp}"
                )
                shutil.copytree(source_dir, backup_path)
                print(f"✅ Backup created: {backup_path}")
            
            return True
            
        except Exception as e:
            print(f"❌ Backup failed: {e}")
            return False
    
    def get_directory_size(self, directory: str) -> Dict:
        """
        Calculate total directory size
        
        Args:
            directory: Directory path
        
        Returns:
            Size statistics
        """
        print(f"📊 Calculating directory size...")
        
        total_size = 0
        file_count = 0
        
        try:
            for dirpath, dirnames, filenames in os.walk(directory):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        total_size += os.path.getsize(filepath)
                        file_count += 1
                    except:
                        pass
            
            stats = {
                "total_bytes": total_size,
                "total_mb": round(total_size / (1024 * 1024), 2),
                "total_gb": round(total_size / (1024 * 1024 * 1024), 2),
                "file_count": file_count
            }
            
            print(f"✅ Size: {stats['total_gb']} GB ({file_count} files)")
            return stats
            
        except Exception as e:
            print(f"❌ Size calculation failed: {e}")
            return {"total_bytes": 0, "total_mb": 0, "total_gb": 0, "file_count": 0}
    
    def clean_downloads(self, days_old: int = 30, dry_run: bool = True) -> int:
        """
        Clean old downloads
        
        Args:
            days_old: Age threshold
            dry_run: Test mode
        
        Returns:
            Number of files cleaned
        """
        print(f"🗑️  Cleaning Downloads folder...")
        deleted = self.cleanup_old_files(self.downloads, days_old, dry_run)
        return len(deleted)
    
    def organize_downloads(self) -> int:
        """
        Organize downloads by file type
        
        Returns:
            Number of files organized
        """
        print(f"📂 Organizing Downloads folder...")
        return self.organize_by_type(self.downloads)


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║      📁 JARVIS FILE MANAGER DEMO 📁             ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create file manager
    fm = FileManager()
    
    print("\n🧪 Test 1: Find Python files")
    print("=" * 50)
    
    py_files = fm.find_files(
        os.getcwd(),
        extension=".py",
        recursive=True
    )
    print(f"Found {len(py_files)} Python files")
    for f in py_files[:5]:
        print(f"  - {f}")
    
    print("\n\n🧪 Test 2: Downloads folder stats")
    print("=" * 50)
    
    stats = fm.get_directory_size(fm.downloads)
    print(f"Downloads: {stats['total_gb']} GB, {stats['file_count']} files")
    
    print("\n\n🧪 Test 3: Find old files (DRY RUN)")
    print("=" * 50)
    
    old_files = fm.cleanup_old_files(fm.downloads, days_old=90, dry_run=True)
    print(f"Would delete {len(old_files)} files older than 90 days")
    
    print("\n✅ All tests complete!")
