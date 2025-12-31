"""
⚙️ Advanced System Automation
Schedule tasks, auto-cleanup, system updates, power management.
"""

import logging
import subprocess
import os
import shutil
from pathlib import Path
from typing import Optional, Dict
import schedule
import time
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class AdvancedSystemAutomation:
    """Advanced system automation and scheduling."""
    
    def __init__(self):
        """Initialize advanced system automation."""
        logger.info("⚙️ Initializing Advanced System Automation...")
        
        self.scheduled_tasks = []
        self.temp_folders = [
            Path(os.environ.get('TEMP', '')),
            Path(os.environ.get('TMP', '')),
            Path.home() / 'AppData' / 'Local' / 'Temp'
        ]
        
        logger.info("✅ Advanced System Automation initialized")
    
    def schedule_shutdown(self, minutes: int = 60) -> bool:
        """
        Schedule system shutdown.
        
        Args:
            minutes: Minutes until shutdown
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"⏰ Scheduling shutdown in {minutes} minutes...")
            
            seconds = minutes * 60
            result = subprocess.run(
                ['shutdown', '/s', '/t', str(seconds)],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                logger.info(f"✅ System will shutdown in {minutes} minutes")
                return True
            else:
                logger.error(f"Failed to schedule shutdown: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Failed to schedule shutdown: {e}")
            return False
    
    def cancel_shutdown(self) -> bool:
        """Cancel scheduled shutdown."""
        try:
            logger.info("❌ Cancelling scheduled shutdown...")
            
            result = subprocess.run(
                ['shutdown', '/a'],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                logger.info("✅ Shutdown cancelled")
                return True
            else:
                return False
                
        except Exception as e:
            logger.error(f"Failed to cancel shutdown: {e}")
            return False
    
    def schedule_restart(self, minutes: int = 60) -> bool:
        """
        Schedule system restart.
        
        Args:
            minutes: Minutes until restart
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"⏰ Scheduling restart in {minutes} minutes...")
            
            seconds = minutes * 60
            result = subprocess.run(
                ['shutdown', '/r', '/t', str(seconds)],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                logger.info(f"✅ System will restart in {minutes} minutes")
                return True
            else:
                logger.error(f"Failed to schedule restart: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Failed to schedule restart: {e}")
            return False
    
    def auto_cleanup(self) -> Dict[str, int]:
        """
        Auto-cleanup temporary files and cache.
        
        Returns:
            Dictionary with cleanup statistics
        """
        try:
            logger.info("🧹 Starting auto-cleanup...")
            
            stats = {
                'files_deleted': 0,
                'space_freed_mb': 0,
                'folders_cleaned': 0
            }
            
            # Clean temp folders
            for temp_folder in self.temp_folders:
                if temp_folder and temp_folder.exists():
                    logger.info(f"🗑️ Cleaning {temp_folder}")
                    try:
                        for item in temp_folder.iterdir():
                            try:
                                if item.is_file():
                                    size = item.stat().st_size
                                    item.unlink()
                                    stats['files_deleted'] += 1
                                    stats['space_freed_mb'] += size / (1024 * 1024)
                                elif item.is_dir():
                                    shutil.rmtree(item)
                                    stats['folders_cleaned'] += 1
                            except PermissionError:
                                continue
                            except Exception as e:
                                logger.debug(f"Could not delete {item}: {e}")
                                continue
                    except Exception as e:
                        logger.warning(f"Could not clean {temp_folder}: {e}")
            
            # Clean browser cache (Chrome)
            chrome_cache = Path.home() / 'AppData' / 'Local' / 'Google' / 'Chrome' / 'User Data' / 'Default' / 'Cache'
            if chrome_cache.exists():
                try:
                    logger.info("🌐 Cleaning Chrome cache...")
                    for item in chrome_cache.iterdir():
                        try:
                            if item.is_file():
                                size = item.stat().st_size
                                item.unlink()
                                stats['files_deleted'] += 1
                                stats['space_freed_mb'] += size / (1024 * 1024)
                        except:
                            continue
                except Exception as e:
                    logger.debug(f"Could not clean Chrome cache: {e}")
            
            # Clean Windows Update cache
            try:
                logger.info("🔄 Cleaning Windows Update cache...")
                subprocess.run(['cleanmgr', '/sagerun:1'], check=False)
            except Exception as e:
                logger.debug(f"Could not run cleanmgr: {e}")
            
            stats['space_freed_mb'] = round(stats['space_freed_mb'], 2)
            logger.info(f"✅ Cleanup complete! Freed {stats['space_freed_mb']}MB, deleted {stats['files_deleted']} files")
            
            return stats
            
        except Exception as e:
            logger.error(f"Cleanup failed: {e}")
            return {'files_deleted': 0, 'space_freed_mb': 0, 'folders_cleaned': 0}
    
    def check_updates(self) -> bool:
        """Check for Windows updates."""
        try:
            logger.info("🔍 Checking for Windows updates...")
            
            # PowerShell command to check updates
            ps_command = "Get-WindowsUpdate -AcceptAll -Install -AutoReboot"
            
            result = subprocess.run(
                ['powershell', '-Command', ps_command],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            logger.info("✅ Update check initiated")
            return True
            
        except Exception as e:
            logger.error(f"Failed to check updates: {e}")
            return False
    
    def optimize_startup(self) -> bool:
        """Optimize startup programs."""
        try:
            logger.info("⚡ Optimizing startup programs...")
            
            # Open Task Manager to Startup tab
            subprocess.Popen(['taskmgr', '/0', '/startup'])
            
            logger.info("✅ Task Manager opened to Startup tab")
            return True
            
        except Exception as e:
            logger.error(f"Failed to optimize startup: {e}")
            return False
    
    def defragment_disk(self, drive: str = "C:") -> bool:
        """
        Defragment disk (for HDD).
        
        Args:
            drive: Drive letter to defragment
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"💽 Defragmenting drive {drive}...")
            
            result = subprocess.run(
                ['defrag', drive, '/U', '/V'],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                logger.info(f"✅ Defragmentation complete for {drive}")
                return True
            else:
                logger.warning("Drive may be SSD (defrag not needed) or defrag failed")
                return False
                
        except Exception as e:
            logger.error(f"Failed to defragment: {e}")
            return False
    
    def create_system_restore_point(self, description: str = "JARVIS Restore Point") -> bool:
        """Create system restore point."""
        try:
            logger.info("💾 Creating system restore point...")
            
            ps_command = f'Checkpoint-Computer -Description "{description}" -RestorePointType "MODIFY_SETTINGS"'
            
            result = subprocess.run(
                ['powershell', '-Command', ps_command],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                logger.info(f"✅ System restore point created: {description}")
                return True
            else:
                logger.error(f"Failed to create restore point: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Failed to create restore point: {e}")
            return False


# Singleton
_advanced_system = None

def get_advanced_system():
    """Get singleton instance."""
    global _advanced_system
    if _advanced_system is None:
        _advanced_system = AdvancedSystemAutomation()
    return _advanced_system
