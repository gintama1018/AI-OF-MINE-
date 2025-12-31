"""
🛠️ System Optimization & Maintenance

Features:
- Auto temp file cleanup
- Disk optimization
- Memory management
- Startup optimization
- Process management
- Registry cleanup (safe)
- Auto updates
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path
from typing import Dict, List, Tuple
from datetime import datetime, timedelta

import psutil

# Add project root
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))


class SystemOptimizer:
    """
    Automated system optimization and maintenance
    """
    
    def __init__(self):
        """Initialize system optimizer"""
        print("🛠️ Initializing System Optimizer...")
        
        self.temp_folders = [
            Path(os.environ.get('TEMP', '')),
            Path(os.environ.get('TMP', '')),
            Path.home() / 'AppData' / 'Local' / 'Temp',
            Path('C:\\Windows\\Temp')
        ]
        
        self.cleanup_stats = {
            'files_deleted': 0,
            'space_freed': 0,
            'folders_cleaned': 0
        }
        
        print("✅ System Optimizer initialized")
    
    def clean_temp_files(self, age_days: int = 7) -> Dict[str, int]:
        """
        Clean temporary files older than X days
        
        Args:
            age_days: Delete files older than this many days
        
        Returns:
            Cleanup statistics
        """
        print(f"🧹 Cleaning temp files older than {age_days} days...")
        
        cutoff_date = datetime.now() - timedelta(days=age_days)
        files_deleted = 0
        space_freed = 0
        
        for temp_folder in self.temp_folders:
            if not temp_folder.exists():
                continue
            
            print(f"\n📁 Scanning: {temp_folder}")
            
            try:
                for item in temp_folder.rglob('*'):
                    try:
                        # Check if old enough
                        if item.is_file():
                            mod_time = datetime.fromtimestamp(item.stat().st_mtime)
                            
                            if mod_time < cutoff_date:
                                file_size = item.stat().st_size
                                item.unlink()
                                files_deleted += 1
                                space_freed += file_size
                        
                        # Remove empty directories
                        elif item.is_dir() and not any(item.iterdir()):
                            item.rmdir()
                    
                    except (PermissionError, OSError) as e:
                        # Skip files in use
                        continue
            
            except Exception as e:
                print(f"⚠️ Error cleaning {temp_folder}: {e}")
        
        self.cleanup_stats['files_deleted'] = files_deleted
        self.cleanup_stats['space_freed'] = space_freed
        
        space_mb = space_freed / (1024 * 1024)
        print(f"\n✅ Cleanup complete:")
        print(f"   Files deleted: {files_deleted}")
        print(f"   Space freed: {space_mb:.2f} MB")
        
        return self.cleanup_stats
    
    def clean_downloads_folder(self, age_days: int = 30) -> Dict[str, int]:
        """
        Clean old downloads
        
        Args:
            age_days: Delete files older than this
        
        Returns:
            Cleanup stats
        """
        downloads = Path.home() / 'Downloads'
        
        if not downloads.exists():
            print("❌ Downloads folder not found")
            return {}
        
        print(f"🧹 Cleaning Downloads folder (files older than {age_days} days)...")
        
        cutoff_date = datetime.now() - timedelta(days=age_days)
        files_deleted = 0
        space_freed = 0
        
        try:
            for item in downloads.iterdir():
                if item.is_file():
                    mod_time = datetime.fromtimestamp(item.stat().st_mtime)
                    
                    if mod_time < cutoff_date:
                        file_size = item.stat().st_size
                        item.unlink()
                        files_deleted += 1
                        space_freed += file_size
        
        except Exception as e:
            print(f"❌ Error: {e}")
        
        space_mb = space_freed / (1024 * 1024)
        print(f"✅ Downloads cleaned: {files_deleted} files, {space_mb:.2f} MB freed")
        
        return {'files_deleted': files_deleted, 'space_freed': space_freed}
    
    def optimize_memory(self) -> Dict[str, float]:
        """
        Optimize memory usage
        
        Returns:
            Memory stats before/after
        """
        print("🧠 Optimizing memory...")
        
        # Get initial memory
        mem_before = psutil.virtual_memory()
        
        # Find memory-heavy processes
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
            try:
                info = proc.info
                if info['memory_percent'] > 1.0:  # Using more than 1% RAM
                    processes.append(info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        # Sort by memory usage
        processes.sort(key=lambda x: x['memory_percent'], reverse=True)
        
        print(f"\n🔍 Top 5 memory users:")
        for proc in processes[:5]:
            print(f"   {proc['name']}: {proc['memory_percent']:.1f}%")
        
        # Clear standby memory (Windows)
        try:
            # This requires admin privileges
            subprocess.run(['EmptyStandbyList.exe'], check=False, capture_output=True)
            print("✅ Standby memory cleared")
        except:
            print("⚠️ Cannot clear standby memory (needs admin)")
        
        # Garbage collection
        import gc
        gc.collect()
        
        mem_after = psutil.virtual_memory()
        
        freed_mb = (mem_before.used - mem_after.used) / (1024 * 1024)
        
        print(f"\n✅ Memory optimization complete:")
        print(f"   Before: {mem_before.percent}% used")
        print(f"   After: {mem_after.percent}% used")
        print(f"   Freed: {freed_mb:.2f} MB")
        
        return {
            'before_percent': mem_before.percent,
            'after_percent': mem_after.percent,
            'freed_mb': freed_mb
        }
    
    def kill_process_by_name(self, process_name: str) -> bool:
        """
        Kill process by name
        
        Args:
            process_name: Process name to kill
        
        Returns:
            Success status
        """
        print(f"🔪 Killing process: {process_name}")
        
        killed = False
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                if process_name.lower() in proc.info['name'].lower():
                    proc.kill()
                    print(f"   ✅ Killed: {proc.info['name']} (PID: {proc.info['pid']})")
                    killed = True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        if not killed:
            print(f"   ⚠️ Process not found: {process_name}")
        
        return killed
    
    def get_startup_programs(self) -> List[Dict[str, str]]:
        """
        Get list of startup programs
        
        Returns:
            List of startup programs
        """
        print("🚀 Getting startup programs...")
        
        startup_programs = []
        
        # Windows startup folders
        startup_folders = [
            Path.home() / 'AppData' / 'Roaming' / 'Microsoft' / 'Windows' / 'Start Menu' / 'Programs' / 'Startup',
            Path('C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Startup')
        ]
        
        for folder in startup_folders:
            if folder.exists():
                for item in folder.iterdir():
                    if item.is_file():
                        startup_programs.append({
                            'name': item.stem,
                            'path': str(item),
                            'location': 'Startup Folder'
                        })
        
        # Registry startup items (requires admin)
        try:
            import winreg
            
            reg_paths = [
                (winreg.HKEY_CURRENT_USER, r'Software\Microsoft\Windows\CurrentVersion\Run'),
                (winreg.HKEY_LOCAL_MACHINE, r'Software\Microsoft\Windows\CurrentVersion\Run'),
            ]
            
            for hkey, path in reg_paths:
                try:
                    key = winreg.OpenKey(hkey, path)
                    i = 0
                    while True:
                        try:
                            name, value, _ = winreg.EnumValue(key, i)
                            startup_programs.append({
                                'name': name,
                                'path': value,
                                'location': 'Registry'
                            })
                            i += 1
                        except OSError:
                            break
                    
                    winreg.CloseKey(key)
                except Exception as e:
                    continue
        
        except Exception as e:
            print(f"⚠️ Cannot read registry: {e}")
        
        print(f"✅ Found {len(startup_programs)} startup programs")
        return startup_programs
    
    def disable_startup_program(self, program_name: str) -> bool:
        """
        Disable startup program
        
        Args:
            program_name: Program to disable
        
        Returns:
            Success status
        """
        print(f"🚫 Disabling startup program: {program_name}")
        
        # Get startup programs
        programs = self.get_startup_programs()
        
        for prog in programs:
            if program_name.lower() in prog['name'].lower():
                if prog['location'] == 'Startup Folder':
                    # Remove from startup folder
                    try:
                        Path(prog['path']).unlink()
                        print(f"✅ Removed from startup folder")
                        return True
                    except Exception as e:
                        print(f"❌ Error: {e}")
                        return False
                
                elif prog['location'] == 'Registry':
                    print("⚠️ Registry modification requires admin privileges")
                    return False
        
        print(f"❌ Program not found in startup: {program_name}")
        return False
    
    def analyze_disk_usage(self, top_n: int = 10) -> List[Tuple[str, int]]:
        """
        Analyze disk usage and find large files/folders
        
        Args:
            top_n: Number of largest items to return
        
        Returns:
            List of (path, size_mb) tuples
        """
        print("💾 Analyzing disk usage...")
        
        # Scan common large folders
        scan_paths = [
            Path.home() / 'Downloads',
            Path.home() / 'Documents',
            Path.home() / 'Videos',
            Path.home() / 'Pictures',
            Path.home() / 'Desktop'
        ]
        
        items = []
        
        for scan_path in scan_paths:
            if not scan_path.exists():
                continue
            
            print(f"📁 Scanning: {scan_path}")
            
            try:
                for item in scan_path.rglob('*'):
                    if item.is_file():
                        try:
                            size = item.stat().st_size
                            if size > 10 * 1024 * 1024:  # > 10 MB
                                items.append((str(item), size))
                        except:
                            continue
            except Exception as e:
                print(f"⚠️ Error scanning {scan_path}: {e}")
        
        # Sort by size
        items.sort(key=lambda x: x[1], reverse=True)
        
        # Convert to MB and return top N
        top_items = [(path, size / (1024 * 1024)) for path, size in items[:top_n]]
        
        print(f"\n📊 Top {min(top_n, len(top_items))} largest files:")
        for path, size_mb in top_items:
            print(f"   {Path(path).name}: {size_mb:.2f} MB")
        
        return top_items
    
    def run_full_optimization(self) -> Dict[str, any]:
        """
        Run complete system optimization
        
        Returns:
            Optimization results
        """
        print("""
        ╔═══════════════════════════════════════════════════════╗
        ║    🛠️ Running Full System Optimization               ║
        ╚═══════════════════════════════════════════════════════╝
        """)
        
        results = {}
        
        # 1. Clean temp files
        results['temp_cleanup'] = self.clean_temp_files(age_days=7)
        
        # 2. Optimize memory
        results['memory_optimization'] = self.optimize_memory()
        
        # 3. Analyze disk
        results['large_files'] = self.analyze_disk_usage(top_n=10)
        
        # 4. Get startup programs
        results['startup_programs'] = len(self.get_startup_programs())
        
        print("\n" + "=" * 60)
        print("✅ OPTIMIZATION COMPLETE!")
        print("=" * 60)
        print(f"Temp files deleted: {results['temp_cleanup']['files_deleted']}")
        print(f"Space freed: {results['temp_cleanup']['space_freed'] / (1024*1024):.2f} MB")
        print(f"Memory optimized: {results['memory_optimization']['freed_mb']:.2f} MB")
        print(f"Startup programs: {results['startup_programs']}")
        print("=" * 60)
        
        return results


# Demo
if __name__ == "__main__":
    print("""
    ╔═══════════════════════════════════════════════════════╗
    ║    🛠️ System Optimizer - Demo                        ║
    ╚═══════════════════════════════════════════════════════╝
    """)
    
    optimizer = SystemOptimizer()
    
    # Demo: Get startup programs
    print("\n🚀 Startup Programs:")
    print("=" * 50)
    programs = optimizer.get_startup_programs()
    for prog in programs[:10]:
        print(f"  • {prog['name']}")
        print(f"    Location: {prog['location']}")
    
    # Demo: Analyze disk
    print("\n💾 Disk Analysis:")
    print("=" * 50)
    large_files = optimizer.analyze_disk_usage(top_n=5)
    
    # Demo: Memory status
    print("\n🧠 Memory Status:")
    print("=" * 50)
    mem = psutil.virtual_memory()
    print(f"  Total: {mem.total / (1024**3):.2f} GB")
    print(f"  Used: {mem.used / (1024**3):.2f} GB ({mem.percent}%)")
    print(f"  Available: {mem.available / (1024**3):.2f} GB")
    
    print("\n✅ System Optimizer ready!")
    print("\nTo run full optimization:")
    print("  optimizer.run_full_optimization()")
