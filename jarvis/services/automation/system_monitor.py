"""
📊 JARVIS System Monitor
Monitor CPU, RAM, disk, network, battery, temperature
"""

import psutil
import time
from typing import Dict, List, Optional, Callable
from dataclasses import dataclass
from datetime import datetime
import threading


@dataclass
class SystemAlert:
    """System alert notification"""
    timestamp: datetime
    severity: str  # info, warning, critical
    component: str  # cpu, ram, disk, network, battery
    message: str
    value: float
    threshold: float


class SystemMonitor:
    """
    Real-time system monitoring with alerts
    
    Features:
    - CPU usage monitoring
    - RAM usage monitoring
    - Disk usage monitoring
    - Network speed monitoring
    - Battery status
    - Temperature monitoring
    - Alert system
    - Background monitoring
    """
    
    def __init__(self):
        """Initialize system monitor"""
        self.alerts: List[SystemAlert] = []
        self.monitoring = False
        self.monitor_thread: Optional[threading.Thread] = None
        
        # Alert thresholds
        self.thresholds = {
            "cpu": 80.0,       # CPU usage %
            "ram": 85.0,       # RAM usage %
            "disk": 90.0,      # Disk usage %
            "battery": 20.0,   # Battery % (low)
            "temp": 80.0       # CPU temp °C
        }
        
        # Callbacks
        self.alert_callbacks: List[Callable] = []
        
        print("📊 System Monitor initialized")
    
    def get_cpu_usage(self, interval: float = 1.0) -> Dict:
        """
        Get CPU usage statistics
        
        Args:
            interval: Measurement interval
        
        Returns:
            CPU statistics
        """
        try:
            # Overall CPU
            cpu_percent = psutil.cpu_percent(interval=interval)
            
            # Per-core
            cpu_per_core = psutil.cpu_percent(interval=interval, percpu=True)
            
            # CPU frequency
            freq = psutil.cpu_freq()
            
            # CPU count
            cpu_count = psutil.cpu_count(logical=False)
            cpu_count_logical = psutil.cpu_count(logical=True)
            
            stats = {
                "percent": cpu_percent,
                "per_core": cpu_per_core,
                "frequency_mhz": freq.current if freq else 0,
                "cores_physical": cpu_count,
                "cores_logical": cpu_count_logical
            }
            
            return stats
            
        except Exception as e:
            print(f"❌ Failed to get CPU stats: {e}")
            return {}
    
    def get_ram_usage(self) -> Dict:
        """
        Get RAM usage statistics
        
        Returns:
            RAM statistics
        """
        try:
            mem = psutil.virtual_memory()
            
            stats = {
                "total_gb": round(mem.total / (1024**3), 2),
                "available_gb": round(mem.available / (1024**3), 2),
                "used_gb": round(mem.used / (1024**3), 2),
                "percent": mem.percent,
                "free_gb": round(mem.free / (1024**3), 2)
            }
            
            return stats
            
        except Exception as e:
            print(f"❌ Failed to get RAM stats: {e}")
            return {}
    
    def get_disk_usage(self, path: str = "C:\\") -> Dict:
        """
        Get disk usage statistics
        
        Args:
            path: Disk path
        
        Returns:
            Disk statistics
        """
        try:
            disk = psutil.disk_usage(path)
            
            stats = {
                "total_gb": round(disk.total / (1024**3), 2),
                "used_gb": round(disk.used / (1024**3), 2),
                "free_gb": round(disk.free / (1024**3), 2),
                "percent": disk.percent
            }
            
            return stats
            
        except Exception as e:
            print(f"❌ Failed to get disk stats: {e}")
            return {}
    
    def get_network_stats(self) -> Dict:
        """
        Get network statistics
        
        Returns:
            Network statistics
        """
        try:
            # Get initial counters
            net_io_start = psutil.net_io_counters()
            time.sleep(1)
            net_io_end = psutil.net_io_counters()
            
            # Calculate rates
            bytes_sent = net_io_end.bytes_sent - net_io_start.bytes_sent
            bytes_recv = net_io_end.bytes_recv - net_io_start.bytes_recv
            
            stats = {
                "bytes_sent_total": net_io_end.bytes_sent,
                "bytes_recv_total": net_io_end.bytes_recv,
                "bytes_sent_per_sec": bytes_sent,
                "bytes_recv_per_sec": bytes_recv,
                "mb_sent_per_sec": round(bytes_sent / (1024**2), 2),
                "mb_recv_per_sec": round(bytes_recv / (1024**2), 2),
                "packets_sent": net_io_end.packets_sent,
                "packets_recv": net_io_end.packets_recv
            }
            
            return stats
            
        except Exception as e:
            print(f"❌ Failed to get network stats: {e}")
            return {}
    
    def get_battery_status(self) -> Optional[Dict]:
        """
        Get battery status (if available)
        
        Returns:
            Battery statistics or None
        """
        try:
            battery = psutil.sensors_battery()
            
            if battery is None:
                return None
            
            stats = {
                "percent": battery.percent,
                "power_plugged": battery.power_plugged,
                "seconds_left": battery.secsleft if battery.secsleft != psutil.POWER_TIME_UNLIMITED else None,
                "minutes_left": round(battery.secsleft / 60) if battery.secsleft != psutil.POWER_TIME_UNLIMITED else None
            }
            
            return stats
            
        except Exception as e:
            print(f"❌ Failed to get battery stats: {e}")
            return None
    
    def get_temperature(self) -> Optional[Dict]:
        """
        Get CPU temperature (if available)
        
        Returns:
            Temperature statistics or None
        """
        try:
            temps = psutil.sensors_temperatures()
            
            if not temps:
                return None
            
            # Get first available temperature sensor
            for name, entries in temps.items():
                if entries:
                    return {
                        "sensor": name,
                        "current": entries[0].current,
                        "high": entries[0].high,
                        "critical": entries[0].critical
                    }
            
            return None
            
        except Exception as e:
            # Temperature sensors not available on all systems
            return None
    
    def get_running_processes(self, limit: int = 10) -> List[Dict]:
        """
        Get top processes by CPU usage
        
        Args:
            limit: Number of processes to return
        
        Returns:
            List of process info
        """
        try:
            processes = []
            
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    pinfo = proc.info
                    processes.append({
                        "pid": pinfo['pid'],
                        "name": pinfo['name'],
                        "cpu_percent": pinfo['cpu_percent'],
                        "memory_percent": round(pinfo['memory_percent'], 2)
                    })
                except:
                    pass
            
            # Sort by CPU usage
            processes.sort(key=lambda x: x['cpu_percent'], reverse=True)
            
            return processes[:limit]
            
        except Exception as e:
            print(f"❌ Failed to get processes: {e}")
            return []
    
    def get_system_summary(self) -> Dict:
        """
        Get comprehensive system summary
        
        Returns:
            Complete system statistics
        """
        print("📊 Gathering system stats...")
        
        summary = {
            "timestamp": datetime.now(),
            "cpu": self.get_cpu_usage(),
            "ram": self.get_ram_usage(),
            "disk": self.get_disk_usage(),
            "network": self.get_network_stats(),
            "battery": self.get_battery_status(),
            "temperature": self.get_temperature(),
            "top_processes": self.get_running_processes(5)
        }
        
        return summary
    
    def print_summary(self, summary: Optional[Dict] = None):
        """
        Pretty print system summary
        
        Args:
            summary: Summary dict (None = get new)
        """
        if summary is None:
            summary = self.get_system_summary()
        
        print(f"""
╔══════════════════════════════════════════════════╗
║            📊 SYSTEM MONITOR                     ║
╚══════════════════════════════════════════════════╝

⏰ Time: {summary['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}

🔲 CPU:
  Usage: {summary['cpu'].get('percent', 0):.1f}%
  Cores: {summary['cpu'].get('cores_physical', 0)} physical, {summary['cpu'].get('cores_logical', 0)} logical
  Frequency: {summary['cpu'].get('frequency_mhz', 0):.0f} MHz

💾 RAM:
  Used: {summary['ram'].get('used_gb', 0)} GB / {summary['ram'].get('total_gb', 0)} GB ({summary['ram'].get('percent', 0):.1f}%)
  Available: {summary['ram'].get('available_gb', 0)} GB

💿 Disk:
  Used: {summary['disk'].get('used_gb', 0)} GB / {summary['disk'].get('total_gb', 0)} GB ({summary['disk'].get('percent', 0):.1f}%)
  Free: {summary['disk'].get('free_gb', 0)} GB

🌐 Network:
  Upload: {summary['network'].get('mb_sent_per_sec', 0):.2f} MB/s
  Download: {summary['network'].get('mb_recv_per_sec', 0):.2f} MB/s
        """)
        
        # Battery (if available)
        if summary['battery']:
            battery = summary['battery']
            status = "🔌 Charging" if battery['power_plugged'] else "🔋 On Battery"
            time_left = f"{battery['minutes_left']} min" if battery['minutes_left'] else "∞"
            print(f"""🔋 Battery:
  Status: {status}
  Level: {battery['percent']:.0f}%
  Time Left: {time_left}
""")
        
        # Temperature (if available)
        if summary['temperature']:
            temp = summary['temperature']
            print(f"""🌡️  Temperature:
  Sensor: {temp['sensor']}
  Current: {temp['current']:.1f}°C
""")
        
        # Top processes
        print("📊 Top Processes:")
        for proc in summary['top_processes']:
            print(f"  {proc['name']:<25} CPU: {proc['cpu_percent']:>5.1f}%  RAM: {proc['memory_percent']:>5.1f}%")
    
    def check_thresholds(self, summary: Dict) -> List[SystemAlert]:
        """
        Check if any metrics exceed thresholds
        
        Args:
            summary: System summary
        
        Returns:
            List of alerts
        """
        alerts = []
        timestamp = datetime.now()
        
        # Check CPU
        cpu_percent = summary['cpu'].get('percent', 0)
        if cpu_percent > self.thresholds['cpu']:
            alerts.append(SystemAlert(
                timestamp=timestamp,
                severity="warning",
                component="cpu",
                message=f"High CPU usage: {cpu_percent:.1f}%",
                value=cpu_percent,
                threshold=self.thresholds['cpu']
            ))
        
        # Check RAM
        ram_percent = summary['ram'].get('percent', 0)
        if ram_percent > self.thresholds['ram']:
            alerts.append(SystemAlert(
                timestamp=timestamp,
                severity="warning",
                component="ram",
                message=f"High RAM usage: {ram_percent:.1f}%",
                value=ram_percent,
                threshold=self.thresholds['ram']
            ))
        
        # Check Disk
        disk_percent = summary['disk'].get('percent', 0)
        if disk_percent > self.thresholds['disk']:
            alerts.append(SystemAlert(
                timestamp=timestamp,
                severity="critical",
                component="disk",
                message=f"Low disk space: {disk_percent:.1f}% used",
                value=disk_percent,
                threshold=self.thresholds['disk']
            ))
        
        # Check Battery
        if summary['battery']:
            battery_percent = summary['battery']['percent']
            if not summary['battery']['power_plugged'] and battery_percent < self.thresholds['battery']:
                alerts.append(SystemAlert(
                    timestamp=timestamp,
                    severity="warning",
                    component="battery",
                    message=f"Low battery: {battery_percent:.0f}%",
                    value=battery_percent,
                    threshold=self.thresholds['battery']
                ))
        
        return alerts
    
    def add_alert_callback(self, callback: Callable[[SystemAlert], None]):
        """
        Add callback for alerts
        
        Args:
            callback: Function to call on alert
        """
        self.alert_callbacks.append(callback)
    
    def _monitor_loop(self, interval: int):
        """Background monitoring loop"""
        while self.monitoring:
            summary = self.get_system_summary()
            alerts = self.check_thresholds(summary)
            
            # Store alerts
            self.alerts.extend(alerts)
            
            # Trigger callbacks
            for alert in alerts:
                for callback in self.alert_callbacks:
                    try:
                        callback(alert)
                    except Exception as e:
                        print(f"❌ Alert callback failed: {e}")
            
            time.sleep(interval)
    
    def start_monitoring(self, interval: int = 5):
        """
        Start background monitoring
        
        Args:
            interval: Check interval in seconds
        """
        if self.monitoring:
            print("⚠️  Already monitoring")
            return
        
        print(f"▶️  Starting system monitoring (interval: {interval}s)...")
        
        self.monitoring = True
        self.monitor_thread = threading.Thread(
            target=self._monitor_loop,
            args=(interval,),
            daemon=True
        )
        self.monitor_thread.start()
        
        print("✅ Monitoring started")
    
    def stop_monitoring(self):
        """Stop background monitoring"""
        if not self.monitoring:
            print("⚠️  Not monitoring")
            return
        
        print("⏸️  Stopping system monitoring...")
        
        self.monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=2)
        
        print("✅ Monitoring stopped")


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║        📊 JARVIS SYSTEM MONITOR DEMO 📊         ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create monitor
    monitor = SystemMonitor()
    
    # Get and print summary
    monitor.print_summary()
    
    # Test background monitoring
    print("\n\n🧪 Testing background monitoring for 15 seconds...")
    print("=" * 50)
    
    # Add alert callback
    def on_alert(alert: SystemAlert):
        print(f"🚨 ALERT [{alert.severity.upper()}]: {alert.message}")
    
    monitor.add_alert_callback(on_alert)
    
    # Start monitoring
    monitor.start_monitoring(interval=5)
    
    time.sleep(15)
    
    # Stop monitoring
    monitor.stop_monitoring()
    
    # Show alerts
    if monitor.alerts:
        print(f"\n📋 Alerts generated: {len(monitor.alerts)}")
        for alert in monitor.alerts:
            print(f"  - {alert.message}")
    else:
        print("\n✅ No alerts generated")
    
    print("\n✅ Test complete!")
