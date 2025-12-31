"""
📁 File Management Service
File operations, search, organization, and smart file handling.
"""

import os
import shutil
import logging
from pathlib import Path
from typing import List, Dict, Optional
import json
from datetime import datetime
import mimetypes

logger = logging.getLogger(__name__)


class FileManager:
    """Advanced file management with search and organization."""
    
    def __init__(self):
        """Initialize file manager."""
        logger.info("📁 Initializing File Manager...")
        
        # Common directories
        self.desktop = Path.home() / "Desktop"
        self.documents = Path.home() / "Documents"
        self.downloads = Path.home() / "Downloads"
        self.pictures = Path.home() / "Pictures"
        self.videos = Path.home() / "Videos"
        self.music = Path.home() / "Music"
        
        # File history
        self.file_history: List[Dict] = []
        
        logger.info("✅ File Manager initialized")
    
    def create_file(self, path: str, content: str = "") -> bool:
        """Create a new file."""
        try:
            file_path = Path(path)
            file_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            self._add_to_history('create', str(file_path))
            logger.info(f"✅ File created: {file_path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to create file: {e}")
            return False
    
    def delete_file(self, path: str) -> bool:
        """Delete a file."""
        try:
            file_path = Path(path)
            
            if file_path.is_file():
                file_path.unlink()
                self._add_to_history('delete', str(file_path))
                logger.info(f"✅ File deleted: {file_path}")
                return True
            else:
                logger.warning(f"File not found: {file_path}")
                return False
                
        except Exception as e:
            logger.error(f"Failed to delete file: {e}")
            return False
    
    def move_file(self, source: str, destination: str) -> bool:
        """Move a file to another location."""
        try:
            src_path = Path(source)
            dest_path = Path(destination)
            
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src_path), str(dest_path))
            
            self._add_to_history('move', f"{src_path} -> {dest_path}")
            logger.info(f"✅ File moved: {src_path} -> {dest_path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to move file: {e}")
            return False
    
    def copy_file(self, source: str, destination: str) -> bool:
        """Copy a file."""
        try:
            src_path = Path(source)
            dest_path = Path(destination)
            
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(str(src_path), str(dest_path))
            
            self._add_to_history('copy', f"{src_path} -> {dest_path}")
            logger.info(f"✅ File copied: {src_path} -> {dest_path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to copy file: {e}")
            return False
    
    def search_files(self, directory: str, pattern: str, recursive: bool = True) -> List[Path]:
        """Search for files matching pattern."""
        try:
            dir_path = Path(directory)
            
            if recursive:
                matches = list(dir_path.rglob(pattern))
            else:
                matches = list(dir_path.glob(pattern))
            
            logger.info(f"Found {len(matches)} files matching '{pattern}'")
            return matches
            
        except Exception as e:
            logger.error(f"Failed to search files: {e}")
            return []
    
    def get_file_info(self, path: str) -> Optional[Dict]:
        """Get detailed file information."""
        try:
            file_path = Path(path)
            
            if not file_path.exists():
                return None
            
            stat = file_path.stat()
            
            return {
                'name': file_path.name,
                'path': str(file_path.absolute()),
                'size': stat.st_size,
                'size_mb': round(stat.st_size / (1024 * 1024), 2),
                'created': datetime.fromtimestamp(stat.st_ctime).isoformat(),
                'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
                'is_file': file_path.is_file(),
                'is_dir': file_path.is_dir(),
                'extension': file_path.suffix,
                'mime_type': mimetypes.guess_type(str(file_path))[0]
            }
            
        except Exception as e:
            logger.error(f"Failed to get file info: {e}")
            return None
    
    def organize_downloads(self) -> Dict[str, int]:
        """Organize downloads folder by file type."""
        organized = {
            'images': 0,
            'documents': 0,
            'videos': 0,
            'audio': 0,
            'archives': 0,
            'others': 0
        }
        
        # File type mappings
        file_types = {
            'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
            'documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.pptx', '.csv'],
            'videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv'],
            'audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a'],
            'archives': ['.zip', '.rar', '.7z', '.tar', '.gz']
        }
        
        try:
            # Create category folders
            for category in file_types.keys():
                category_dir = self.downloads / category
                category_dir.mkdir(exist_ok=True)
            
            # Move files
            for file_path in self.downloads.iterdir():
                if file_path.is_file():
                    ext = file_path.suffix.lower()
                    
                    moved = False
                    for category, extensions in file_types.items():
                        if ext in extensions:
                            dest = self.downloads / category / file_path.name
                            shutil.move(str(file_path), str(dest))
                            organized[category] += 1
                            moved = True
                            break
                    
                    if not moved:
                        others_dir = self.downloads / 'others'
                        others_dir.mkdir(exist_ok=True)
                        dest = others_dir / file_path.name
                        shutil.move(str(file_path), str(dest))
                        organized['others'] += 1
            
            logger.info(f"✅ Downloads organized: {organized}")
            return organized
            
        except Exception as e:
            logger.error(f"Failed to organize downloads: {e}")
            return organized
    
    def get_recent_files(self, directory: Optional[str] = None, limit: int = 10) -> List[Dict]:
        """Get recently modified files."""
        try:
            dir_path = Path(directory) if directory else self.documents
            
            files = []
            for file_path in dir_path.rglob('*'):
                if file_path.is_file():
                    stat = file_path.stat()
                    files.append({
                        'path': str(file_path),
                        'name': file_path.name,
                        'modified': stat.st_mtime,
                        'modified_str': datetime.fromtimestamp(stat.st_mtime).isoformat()
                    })
            
            # Sort by modification time
            files.sort(key=lambda x: x['modified'], reverse=True)
            
            return files[:limit]
            
        except Exception as e:
            logger.error(f"Failed to get recent files: {e}")
            return []
    
    def get_large_files(self, directory: Optional[str] = None, min_size_mb: int = 100) -> List[Dict]:
        """Find large files."""
        try:
            dir_path = Path(directory) if directory else Path.home()
            min_size = min_size_mb * 1024 * 1024  # Convert to bytes
            
            large_files = []
            for file_path in dir_path.rglob('*'):
                if file_path.is_file():
                    size = file_path.stat().st_size
                    if size >= min_size:
                        large_files.append({
                            'path': str(file_path),
                            'name': file_path.name,
                            'size_mb': round(size / (1024 * 1024), 2)
                        })
            
            # Sort by size
            large_files.sort(key=lambda x: x['size_mb'], reverse=True)
            
            logger.info(f"Found {len(large_files)} files larger than {min_size_mb}MB")
            return large_files
            
        except Exception as e:
            logger.error(f"Failed to find large files: {e}")
            return []
    
    def auto_organize_downloads(self) -> Dict[str, int]:
        """
        Auto-organize downloads folder by file type.
        Creates folders: Images, Documents, Videos, Music, Archives, Others
        
        Returns:
            Dictionary with counts of files moved per category
        """
        try:
            logger.info("🗂️ Auto-organizing downloads folder...")
            
            # Create category folders
            categories = {
                'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
                'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.pptx', '.csv'],
                'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.flv', '.wmv'],
                'Music': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a'],
                'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
                'Executables': ['.exe', '.msi', '.dmg', '.app'],
                'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c']
            }
            
            counts = {cat: 0 for cat in categories}
            counts['Others'] = 0
            
            # Create category folders
            for category in categories:
                category_path = self.downloads / category
                category_path.mkdir(exist_ok=True)
            
            others_path = self.downloads / 'Others'
            others_path.mkdir(exist_ok=True)
            
            # Move files
            for item in self.downloads.iterdir():
                if item.is_file():
                    ext = item.suffix.lower()
                    moved = False
                    
                    for category, extensions in categories.items():
                        if ext in extensions:
                            dest = self.downloads / category / item.name
                            try:
                                shutil.move(str(item), str(dest))
                                counts[category] += 1
                                moved = True
                                logger.info(f"📁 Moved {item.name} to {category}/")
                                break
                            except Exception as e:
                                logger.warning(f"Could not move {item.name}: {e}")
                    
                    if not moved and ext:
                        # Move to Others
                        dest = others_path / item.name
                        try:
                            shutil.move(str(item), str(dest))
                            counts['Others'] += 1
                        except Exception as e:
                            logger.warning(f"Could not move {item.name}: {e}")
            
            total = sum(counts.values())
            logger.info(f"✅ Organized {total} files in downloads folder!")
            self._add_to_history('organize_downloads', f"Organized {total} files")
            
            return counts
            
        except Exception as e:
            logger.error(f"Failed to organize downloads: {e}")
            return {}
    
    def convert_images_to_pdf(self, image_folder: str, output_pdf: str) -> bool:
        """
        Convert all images in a folder to a single PDF.
        
        Args:
            image_folder: Path to folder with images
            output_pdf: Output PDF file path
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"📄 Converting images to PDF: {output_pdf}")
            
            # This would require PIL/Pillow
            # Simplified implementation
            from PIL import Image
            
            folder = Path(image_folder)
            images = []
            
            for ext in ['.jpg', '.jpeg', '.png', '.bmp']:
                images.extend(folder.glob(f'*{ext}'))
            
            if not images:
                logger.warning("No images found to convert")
                return False
            
            # Convert to RGB and save as PDF
            image_list = []
            for img_path in sorted(images):
                img = Image.open(img_path).convert('RGB')
                image_list.append(img)
            
            if image_list:
                image_list[0].save(output_pdf, save_all=True, append_images=image_list[1:])
                logger.info(f"✅ Created PDF with {len(image_list)} images: {output_pdf}")
                self._add_to_history('convert_to_pdf', output_pdf)
                return True
            
            return False
            
        except ImportError:
            logger.error("Pillow not installed. Run: pip install Pillow")
            return False
        except Exception as e:
            logger.error(f"Failed to convert images to PDF: {e}")
            return False
    
    def compress_folder(self, folder_path: str, output_zip: Optional[str] = None) -> Optional[str]:
        """
        Compress a folder to ZIP.
        
        Args:
            folder_path: Path to folder to compress
            output_zip: Output ZIP file path (optional)
            
        Returns:
            Path to created ZIP file
        """
        try:
            logger.info(f"📦 Compressing folder: {folder_path}")
            
            folder = Path(folder_path)
            if not folder.exists():
                logger.error(f"Folder not found: {folder_path}")
                return None
            
            if not output_zip:
                output_zip = str(folder.parent / f"{folder.name}.zip")
            
            shutil.make_archive(
                str(Path(output_zip).with_suffix('')),
                'zip',
                folder
            )
            
            logger.info(f"✅ Created ZIP: {output_zip}")
            self._add_to_history('compress', output_zip)
            return output_zip
            
        except Exception as e:
            logger.error(f"Failed to compress folder: {e}")
            return None
    
    def extract_archive(self, archive_path: str, extract_to: Optional[str] = None) -> bool:
        """
        Extract ZIP/RAR archive.
        
        Args:
            archive_path: Path to archive
            extract_to: Extraction destination (optional)
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"📂 Extracting archive: {archive_path}")
            
            archive = Path(archive_path)
            if not archive.exists():
                logger.error(f"Archive not found: {archive_path}")
                return False
            
            if not extract_to:
                extract_to = str(archive.parent / archive.stem)
            
            shutil.unpack_archive(str(archive), extract_to)
            
            logger.info(f"✅ Extracted to: {extract_to}")
            self._add_to_history('extract', extract_to)
            return True
            
        except Exception as e:
            logger.error(f"Failed to extract archive: {e}")
            return False
    
    def _add_to_history(self, action: str, details: str):
        """Add action to file history."""
        self.file_history.append({
            'action': action,
            'details': details,
            'timestamp': datetime.now().isoformat()
        })
        
        # Keep only last 100 actions
        if len(self.file_history) > 100:
            self.file_history = self.file_history[-100:]


# Singleton
_file_manager_instance: Optional[FileManager] = None


def get_file_manager() -> FileManager:
    """Get file manager singleton."""
    global _file_manager_instance
    
    if _file_manager_instance is None:
        _file_manager_instance = FileManager()
    
    return _file_manager_instance
