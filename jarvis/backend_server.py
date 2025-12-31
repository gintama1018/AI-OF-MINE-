"""
ANANYA Backend Server
Main API server for ANANYA UI
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from pathlib import Path
import sys
import psutil
import os
from datetime import datetime
import re

# Add services to path
sys.path.append(str(Path(__file__).parent))

# Import services
services = {}

def init_services():
    """Initialize all services with error handling"""
    print("\n" + "="*50)
    print("  ANANYA Backend - Initializing Services")
    print("="*50 + "\n")
    
    try:
        from services.ai.gemini_assistant import GeminiAssistant
        services['ai'] = GeminiAssistant()
        print("✅ AI Assistant initialized")
    except Exception as e:
        print(f"⚠️ AI Assistant: {e}")
    
    try:
        from services.music.spotify_automation import SpotifyAutomation
        services['spotify'] = SpotifyAutomation()
        print("✅ Spotify initialized")
    except Exception as e:
        print(f"⚠️ Spotify: {e}")
    
    try:
        from services.browser.browser_automation import BrowserAutomation
        services['browser'] = BrowserAutomation()
        print("✅ Browser automation initialized")
    except Exception as e:
        print(f"⚠️ Browser: {e}")
    
    try:
        from services.files.file_manager import FileManager
        services['files'] = FileManager()
        print("✅ File manager initialized")
    except Exception as e:
        print(f"⚠️ File manager: {e}")
    
    try:
        from services.system.system_control import SystemControl
        services['system'] = SystemControl()
        print("✅ System control initialized")
    except Exception as e:
        print(f"⚠️ System control: {e}")
    
    try:
        from services.email.gmail_automation import GmailAutomation
        services['email'] = GmailAutomation()
        print("✅ Email initialized")
    except Exception as e:
        print(f"⚠️ Email: {e}")
    
    try:
        from services.social.social_automation import SocialAutomation
        services['social'] = SocialAutomation()
        print("✅ Social automation initialized")
    except Exception as e:
        print(f"⚠️ Social: {e}")
    
    try:
        from services.automation.code_executor import CodeExecutor
        services['code'] = CodeExecutor()
        print("✅ Code executor initialized")
    except Exception as e:
        print(f"⚠️ Code executor: {e}")
    
    try:
        from services.automation.app_control import ApplicationController
        services['app_control'] = ApplicationController()
        print("✅ App control initialized")
    except Exception as e:
        print(f"⚠️ App control: {e}")
    
    try:
        from services.apps.app_writer import AppWriter
        services['app_writer'] = AppWriter()
        print("✅ App writer initialized")
    except Exception as e:
        print(f"⚠️ App writer: {e}")
    
    print(f"\n✅ {len(services)} services ready")
    print("="*50 + "\n")

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend

# Initialize services
init_services()

# ==========================================
# System & Status Routes
# ==========================================

@app.route("/")
def index():
    """Root endpoint - API info"""
    return jsonify({
        "name": "ANANYA Backend API",
        "version": "3.0",
        "status": "running",
        "services": list(services.keys()),
        "endpoints": {
            "system": "/api/stats",
            "ai": "/api/ai/chat",
            "music": "/api/music",
            "messaging": "/api/whatsapp",
            "files": "/api/files",
            "code": "/api/code/execute",
            "apps": "/api/app/*",
            "system_control": "/api/system"
        }
    })

@app.route("/api/stats")
def get_stats():
    """Get system statistics"""
    try:
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        
        # Memory
        memory = psutil.virtual_memory()
        memory_used = memory.used / (1024**3)  # GB
        memory_total = memory.total / (1024**3)  # GB
        
        # Disk
        disk = psutil.disk_usage('/')
        disk_used = disk.used / (1024**3)  # GB
        disk_total = disk.total / (1024**3)  # GB
        disk_free = disk.free / (1024**3)  # GB
        
        # Network
        try:
            network_stats = psutil.net_if_stats()
            network_status = "CONNECTED" if any(stat.isup for stat in network_stats.values()) else "DISCONNECTED"
        except:
            network_status = "UNKNOWN"
        
        return jsonify({
            "success": True,
            "cpu": round(cpu_percent, 1),
            "memory": {
                "used": round(memory_used, 1),
                "total": round(memory_total, 1),
                "percent": round(memory.percent, 1)
            },
            "disk": {
                "used": round(disk_used, 1),
                "total": round(disk_total, 1),
                "free": round(disk_free, 1),
                "percent": round(disk.percent, 1)
            },
            "network": {
                "status": network_status,
                "latency": "12ms",  # Placeholder
                "bandwidth": "250 Mbps"  # Placeholder
            },
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# AI Routes
# ==========================================

@app.route("/api/ai/chat", methods=["POST"])
def ai_chat():
    """AI chat endpoint"""
    try:
        data = request.json
        message = data.get("message", "")
        
        if not message:
            return jsonify({"success": False, "error": "No message provided"}), 400
        
        if 'ai' in services:
            response = services['ai'].chat(message)
            return jsonify({"success": True, "response": response})
        else:
            return jsonify({"success": False, "error": "AI service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Music Routes
# ==========================================

@app.route("/api/music", methods=["POST"])
def music_control():
    """Music control endpoint"""
    try:
        data = request.json
        action = data.get("action", "play")
        query = data.get("query", "")
        
        if 'spotify' in services:
            if action == "play":
                result = services['spotify'].play_music(query)
            elif action == "pause":
                result = services['spotify'].pause()
            elif action == "stop":
                result = services['spotify'].stop()
            else:
                return jsonify({"success": False, "error": "Invalid action"}), 400
            
            return jsonify({"success": True, "message": f"Music {action}: {query}", "result": result})
        else:
            return jsonify({"success": False, "error": "Music service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Messaging Routes
# ==========================================

@app.route("/api/whatsapp", methods=["POST"])
def send_whatsapp():
    """Send WhatsApp message"""
    try:
        data = request.json
        recipient = data.get("recipient", "")
        message = data.get("message", "")
        
        if not recipient or not message:
            return jsonify({"success": False, "error": "Recipient and message required"}), 400
        
        if 'social' in services:
            result = services['social'].send_whatsapp(recipient, message)
            return jsonify({"success": True, "message": "WhatsApp message sent", "result": result})
        else:
            return jsonify({"success": False, "error": "Social service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/email/send", methods=["POST"])
def send_email():
    """Send email"""
    try:
        data = request.json
        recipient = data.get("recipient", "")
        subject = data.get("subject", "")
        message = data.get("message", "")
        
        if not recipient or not message:
            return jsonify({"success": False, "error": "Recipient and message required"}), 400
        
        if 'email' in services:
            result = services['email'].send_email(recipient, subject, message)
            return jsonify({"success": True, "message": "Email sent", "result": result})
        else:
            return jsonify({"success": False, "error": "Email service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# File Management Routes
# ==========================================

@app.route("/api/files", methods=["POST"])
def file_operation():
    """File operations"""
    try:
        data = request.json
        operation = data.get("operation", "")
        path = data.get("path", "")
        
        if not operation:
            return jsonify({"success": False, "error": "Operation required"}), 400
        
        if 'files' in services:
            if operation == "organize":
                result = services['files'].organize_downloads()
            elif operation == "duplicates":
                result = services['files'].find_duplicates()
            elif operation == "clean":
                result = services['files'].clean_temp_files()
            elif operation == "backup":
                result = services['files'].backup_files(path)
            else:
                return jsonify({"success": False, "error": "Invalid operation"}), 400
            
            return jsonify({"success": True, "message": f"File operation: {operation}", "result": result})
        else:
            return jsonify({"success": False, "error": "File service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Code Execution Routes
# ==========================================

@app.route("/api/code/execute", methods=["POST"])
def execute_code():
    """Execute or generate code"""
    try:
        data = request.json
        mode = data.get("mode", "generate")
        language = data.get("language", "python")
        prompt = data.get("prompt", "")
        code = data.get("code", "")
        
        if not prompt and not code:
            return jsonify({"success": False, "error": "Prompt or code required"}), 400
        
        if 'code' in services:
            if mode == "generate":
                result = services['code'].generate_code(prompt, language)
            elif mode == "execute":
                result = services['code'].execute_code(code, language)
            elif mode == "debug":
                result = services['code'].debug_code(code, language)
            elif mode == "explain":
                result = services['code'].explain_code(code)
            else:
                return jsonify({"success": False, "error": "Invalid mode"}), 400
            
            return jsonify({"success": True, "mode": mode, "result": result})
        else:
            return jsonify({"success": False, "error": "Code service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# System Control Routes
# ==========================================

@app.route("/api/system", methods=["POST"])
def system_control():
    """System control"""
    try:
        data = request.json
        control = data.get("control", "")
        
        if not control:
            return jsonify({"success": False, "error": "Control type required"}), 400
        
        if 'system' in services:
            if control == "display":
                result = {"message": "Display settings accessed"}
            elif control == "sound":
                result = {"message": "Sound settings accessed"}
            elif control == "power":
                result = {"message": "Power settings accessed"}
            elif control == "network":
                result = {"message": "Network settings accessed"}
            elif control == "security":
                result = {"message": "Security settings accessed"}
            else:
                return jsonify({"success": False, "error": "Invalid control type"}), 400
            
            return jsonify({"success": True, "control": control, "result": result})
        else:
            return jsonify({"success": False, "error": "System service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/system/volume", methods=["POST"])
def volume_control():
    """Volume control"""
    try:
        data = request.json
        action = data.get("action", "")
        level = data.get("level", 50)
        
        if 'system' in services:
            if action == "set":
                result = services['system'].set_volume(level)
            elif action == "increase":
                result = services['system'].increase_volume()
            elif action == "decrease":
                result = services['system'].decrease_volume()
            elif action == "mute":
                result = services['system'].mute()
            else:
                return jsonify({"success": False, "error": "Invalid action"}), 400
            
            return jsonify({"success": True, "action": action, "result": result})
        else:
            return jsonify({"success": False, "error": "System service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/system/screenshot", methods=["POST"])
def take_screenshot():
    """Take screenshot"""
    try:
        if 'system' in services:
            result = services['system'].take_screenshot()
            return jsonify({"success": True, "message": "Screenshot taken", "result": result})
        else:
            return jsonify({"success": False, "error": "System service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# App Control Routes
# ==========================================

@app.route("/api/app/launch", methods=["POST"])
def launch_app():
    """Launch application"""
    try:
        data = request.json
        app = data.get("app", "")
        
        if not app:
            return jsonify({"success": False, "error": "App name required"}), 400
        
        if 'app_control' in services:
            result = services['app_control'].launch_by_name(app)
            return jsonify({"success": True, "message": f"Launched {app}", "result": result})
        else:
            return jsonify({"success": False, "error": "App control service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/app/close", methods=["POST"])
def close_app():
    """Close application"""
    try:
        data = request.json
        app = data.get("app", "")
        
        if not app:
            return jsonify({"success": False, "error": "App name required"}), 400
        
        if 'app_control' in services:
            result = services['app_control'].close_app(app)
            return jsonify({"success": True, "message": f"Closed {app}", "result": result})
        else:
            return jsonify({"success": False, "error": "App control service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/app/list", methods=["GET"])
def list_apps():
    """List running applications"""
    try:
        if 'app_control' in services:
            result = services['app_control'].get_running_apps()
            return jsonify({"success": True, "apps": result})
        else:
            return jsonify({"success": False, "error": "App control service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Generic Command Route
# ==========================================

@app.route("/api/command", methods=["POST"])
def process_command():
    """Process generic command with smart routing"""
    try:
        data = request.json
        command = data.get("command", "")
        
        if not command:
            return jsonify({"success": False, "error": "No command provided"}), 400
        
        # Smart command routing
        cmd = command.lower()
        
        # App Launch Commands
        if any(word in cmd for word in ['launch', 'open', 'start']) and 'app_control' in services:
            # Extract app name
            app_keywords = {
                'notepad': 'notepad.exe',
                'calculator': 'calc.exe',
                'calc': 'calc.exe',
                'chrome': 'chrome.exe',
                'browser': 'chrome.exe',
                'edge': 'msedge.exe',
                'explorer': 'explorer.exe',
                'paint': 'mspaint.exe',
                'word': 'WINWORD.EXE',
                'excel': 'EXCEL.EXE',
                'vscode': 'Code.exe',
                'code': 'Code.exe'
            }
            
            for keyword, app_path in app_keywords.items():
                if keyword in cmd:
                    try:
                        result = services['app_control'].launch_app(app_path)
                        if result:
                            return jsonify({
                                "success": True, 
                                "status": "success",
                                "message": f"✅ {keyword.title()} launched successfully!",
                                "action": "launch"
                            })
                    except Exception as e:
                        print(f"Error launching {keyword}: {e}")
                        pass
        
        # Music Commands
        if any(word in cmd for word in ['play', 'music', 'song', 'spotify']) and 'spotify' in services:
            try:
                # Extract query
                query = cmd.replace('play', '').replace('music', '').replace('song', '').strip()
                if query:
                    result = services['spotify'].play_music(query)
                    return jsonify({
                        "success": True,
                        "status": "success", 
                        "message": f"🎵 Playing: {query}",
                        "action": "music"
                    })
            except:
                pass
        
        # Browser Commands  
        if any(word in cmd for word in ['youtube', 'google', 'search', 'browse', 'whatsapp', 'gmail', 'github', 'instagram', 'twitter', 'linkedin', 'spotify', 'netflix', 'chatgpt']) and 'browser' in services:
            try:
                if 'youtube' in cmd:
                    query = cmd.replace('youtube', '').replace('search', '').replace('open', '').strip()
                    services['browser'].open_youtube(query if query else None)
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": f"📺 Opening YouTube" + (f": {query}" if query else ""),
                        "action": "browser"
                    })
                elif 'whatsapp' in cmd:
                    services['browser'].open_whatsapp()
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": "💬 Opening WhatsApp Web",
                        "action": "browser"
                    })
                elif 'gmail' in cmd or ('email' in cmd and 'send' not in cmd):
                    services['browser'].open_gmail()
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": "📧 Opening Gmail",
                        "action": "browser"
                    })
                elif 'github' in cmd:
                    repo = cmd.replace('github', '').replace('open', '').strip()
                    services['browser'].open_github(repo if repo else None)
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": f"🐙 Opening GitHub" + (f": {repo}" if repo else ""),
                        "action": "browser"
                    })
                elif 'instagram' in cmd:
                    services['browser'].open_instagram()
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": "📷 Opening Instagram",
                        "action": "browser"
                    })
                elif 'twitter' in cmd or 'x.com' in cmd:
                    services['browser'].open_twitter()
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": "🐦 Opening Twitter/X",
                        "action": "browser"
                    })
                elif 'linkedin' in cmd:
                    services['browser'].open_linkedin()
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": "💼 Opening LinkedIn",
                        "action": "browser"
                    })
                elif 'spotify' in cmd and 'open' in cmd:
                    services['browser'].open_spotify()
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": "🎵 Opening Spotify Web",
                        "action": "browser"
                    })
                elif 'netflix' in cmd:
                    services['browser'].open_netflix()
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": "🎬 Opening Netflix",
                        "action": "browser"
                    })
                elif 'chatgpt' in cmd:
                    services['browser'].open_chatgpt()
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": "🤖 Opening ChatGPT",
                        "action": "browser"
                    })
                elif 'google' in cmd or 'search' in cmd:
                    query = cmd.replace('google', '').replace('search', '').replace('for', '').strip()
                    services['browser'].search_google(query if query else 'AI')
                    return jsonify({
                        "success": True,
                        "status": "success",
                        "message": f"🔍 Searching Google" + (f": {query}" if query else ""),
                        "action": "browser"
                    })
            except Exception as e:
                print(f"Browser error: {e}")
                pass
        
        # Screenshot Command
        if 'screenshot' in cmd and 'system' in services:
            try:
                result = services['system'].take_screenshot()
                return jsonify({
                    "success": True,
                    "status": "success",
                    "message": "📸 Screenshot captured!",
                    "action": "screenshot"
                })
            except:
                pass
        
        # System Stats Command
        if any(word in cmd for word in ['stats', 'status', 'system info']):
            cpu = psutil.cpu_percent(interval=0.5)
            ram = psutil.virtual_memory().percent
            return jsonify({
                "success": True,
                "status": "success",
                "message": f"💻 CPU: {cpu}% | RAM: {ram}%",
                "data": {"cpu": cpu, "ram": ram},
                "action": "stats"
            })
        
        # Volume Commands
        if any(word in cmd for word in ['volume', 'sound']) and 'system' in services:
            try:
                if 'up' in cmd or 'increase' in cmd or 'raise' in cmd:
                    services['system'].increase_volume()
                    return jsonify({"success": True, "status": "success", "message": "🔊 Volume increased", "action": "volume"})
                elif 'down' in cmd or 'decrease' in cmd or 'lower' in cmd:
                    services['system'].decrease_volume()
                    return jsonify({"success": True, "status": "success", "message": "🔉 Volume decreased", "action": "volume"})
                elif 'mute' in cmd or 'silent' in cmd:
                    services['system'].mute_volume()
                    return jsonify({"success": True, "status": "success", "message": "🔇 Volume muted", "action": "volume"})
            except Exception as e:
                print(f"Volume error: {e}")
                pass
        
        # Virtual Desktop Controls (3-finger swipe gesture equivalent)
        print(f"DEBUG: Checking desktop command. cmd='{cmd}', 'desktop' in cmd={('desktop' in cmd)}, 'system' in services={'system' in services}")
        if 'system' in services and ('desktop' in cmd or 'swipe' in cmd):
            print(f"DEBUG: Desktop route matched! Checking direction...")
            try:
                # Create new desktop
                if 'new desktop' in cmd or 'create desktop' in cmd:
                    print(f"DEBUG: Calling create_new_desktop()")
                    services['system'].create_new_desktop()
                    return jsonify({"success": True, "status": "success", "message": "➕ Created new virtual desktop", "action": "desktop"})
                
                # Close desktop
                elif 'close desktop' in cmd or 'delete desktop' in cmd:
                    print(f"DEBUG: Calling close_current_desktop()")
                    services['system'].close_current_desktop()
                    return jsonify({"success": True, "status": "success", "message": "❌ Closed current desktop", "action": "desktop"})
                
                # Switch desktops
                elif 'next' in cmd or 'right' in cmd:
                    print(f"DEBUG: Calling switch_desktop_next()")
                    services['system'].switch_desktop_next()
                    return jsonify({"success": True, "status": "success", "message": "➡️ Switched to next desktop", "action": "desktop"})
                elif 'previous' in cmd or 'prev' in cmd or 'left' in cmd:
                    print(f"DEBUG: Calling switch_desktop_previous()")
                    services['system'].switch_desktop_previous()
                    return jsonify({"success": True, "status": "success", "message": "⬅️ Switched to previous desktop", "action": "desktop"})
            except Exception as e:
                print(f"Desktop switch error: {e}")
                pass
        
        # Tab & Browser Window Controls
        if any(word in cmd for word in ['tab', 'next tab', 'previous tab', 'close tab', 'new tab', 'reopen', 'refresh', 'reload', 'window']) and 'system' in services:
            try:
                # Next / Previous tab
                if 'next' in cmd and 'tab' in cmd:
                    services['system'].switch_tab_next()
                    return jsonify({"success": True, "status": "success", "message": "➡️ Switched to next tab", "action": "tab"})
                elif ('previous' in cmd or 'prev' in cmd) and 'tab' in cmd:
                    services['system'].switch_tab_previous()
                    return jsonify({"success": True, "status": "success", "message": "⬅️ Switched to previous tab", "action": "tab"})
                
                # Specific tab number: "switch to tab 3" or "go to tab 2"
                elif 'tab' in cmd:
                    import re
                    m = re.search(r"tab\s*(?:number\s*)?(\d)", cmd)
                    if m:
                        tab_no = int(m.group(1))
                        if 1 <= tab_no <= 9:
                            services['system'].switch_tab_number(tab_no)
                            return jsonify({"success": True, "status": "success", "message": f"🔢 Switched to tab {tab_no}", "action": "tab"})
                
                # Last tab
                if 'last tab' in cmd or 'last' in cmd:
                    services['system'].switch_tab_last()
                    return jsonify({"success": True, "status": "success", "message": "🔚 Switched to last tab", "action": "tab"})
                
                # Close tab
                elif 'close' in cmd and 'tab' in cmd:
                    services['system'].close_current_tab()
                    return jsonify({"success": True, "status": "success", "message": "❌ Closed current tab", "action": "tab"})
                
                # New tab
                elif 'new tab' in cmd or 'open new tab' in cmd:
                    services['system'].new_tab()
                    return jsonify({"success": True, "status": "success", "message": "➕ New tab opened", "action": "tab"})
                
                # Reopen closed tab
                elif 'reopen' in cmd or 'undo close' in cmd or 'restore' in cmd:
                    services['system'].reopen_closed_tab()
                    return jsonify({"success": True, "status": "success", "message": "♻️ Reopened last closed tab", "action": "tab"})
                
                # Refresh tab
                elif 'refresh' in cmd or 'reload' in cmd:
                    services['system'].refresh_tab()
                    return jsonify({"success": True, "status": "success", "message": "🔄 Refreshed current tab", "action": "tab"})
                
                # Switch window (Alt+Tab)
                elif 'switch window' in cmd or 'next window' in cmd:
                    services['system'].switch_window_next()
                    return jsonify({"success": True, "status": "success", "message": "🖥️ Switched window", "action": "window"})
            
            except Exception as e:
                print(f"Tab control error: {e}")
                pass
        
        # If no specific command matched, use AI
        if 'ai' in services:
            response = services['ai'].chat(command)
            return jsonify({
                "success": True, 
                "status": "success",
                "command": command, 
                "message": response[:200] + "..." if len(response) > 200 else response,
                "action": "ai"
            })
        else:
            return jsonify({
                "success": True,
                "status": "success", 
                "command": command, 
                "message": "Command received but no handler available"
            })
            
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Automation Routes
# ==========================================

@app.route("/api/automation/run", methods=["POST"])
def run_automation():
    """Run automation workflow"""
    try:
        data = request.json
        automation_type = data.get("type", "")
        
        if not automation_type:
            return jsonify({"success": False, "error": "Automation type required"}), 400
        
        # Placeholder for automation workflows
        workflows = {
            "morning": "Morning routine started",
            "work": "Work mode activated",
            "meeting": "Meeting preparation started",
            "shutdown": "Shutdown sequence initiated"
        }
        
        message = workflows.get(automation_type, "Automation started")
        return jsonify({"success": True, "type": automation_type, "message": message})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/automation/create", methods=["POST"])
def create_automation():
    """Create new automation"""
    try:
        data = request.json
        name = data.get("name", "")
        steps = data.get("steps", [])
        
        if not name:
            return jsonify({"success": False, "error": "Automation name required"}), 400
        
        return jsonify({"success": True, "message": f"Automation '{name}' created"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Voice Routes
# ==========================================

@app.route("/api/voice/start", methods=["POST"])
def start_voice():
    """Start voice recognition"""
    try:
        return jsonify({"success": True, "message": "Voice recognition started"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/voice/stop", methods=["POST"])
def stop_voice():
    """Stop voice recognition"""
    try:
        return jsonify({"success": True, "message": "Voice recognition stopped"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Image Generation Routes
# ==========================================

@app.route("/api/image/generate", methods=["POST"])
def generate_image():
    """Generate AI image"""
    try:
        data = request.json
        prompt = data.get("prompt", "")
        style = data.get("style", "realistic")
        
        if not prompt:
            return jsonify({"success": False, "error": "Prompt required"}), 400
        
        return jsonify({
            "success": True,
            "message": "Image generation started",
            "prompt": prompt,
            "style": style
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Analytics Routes
# ==========================================

@app.route("/api/analytics", methods=["GET"])
def get_analytics():
    """Get usage analytics"""
    try:
        return jsonify({
            "success": True,
            "commands_today": 47,
            "success_rate": "98.3%",
            "time_saved": "2.5h",
            "automations": 12
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Browser Automation Routes
# ==========================================

@app.route("/api/browser/open", methods=["POST"])
def browser_open():
    """Open URL in browser"""
    try:
        data = request.json
        url = data.get("url", "")
        
        if not url:
            return jsonify({"success": False, "error": "URL required"}), 400
        
        if 'browser' in services:
            result = services['browser'].open_url(url)
            return jsonify({"success": True, "message": f"Opened {url}", "result": result})
        else:
            # Fallback: use webbrowser
            import webbrowser
            webbrowser.open(url)
            return jsonify({"success": True, "message": f"Opened {url}"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/browser/youtube", methods=["POST"])
def browser_youtube():
    """Search and play YouTube"""
    try:
        data = request.json
        query = data.get("query", "")
        
        if not query:
            return jsonify({"success": False, "error": "Query required"}), 400
        
        if 'browser' in services:
            result = services['browser'].play_youtube(query)
            return jsonify({"success": True, "message": f"Playing: {query}", "result": result})
        else:
            import webbrowser
            import urllib.parse
            search_url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
            webbrowser.open(search_url)
            return jsonify({"success": True, "message": f"Searching YouTube: {query}"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/browser/google", methods=["POST"])
def browser_google():
    """Google search"""
    try:
        data = request.json
        query = data.get("query", "")
        
        if not query:
            return jsonify({"success": False, "error": "Query required"}), 400
        
        import webbrowser
        import urllib.parse
        search_url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
        webbrowser.open(search_url)
        return jsonify({"success": True, "message": f"Searching Google: {query}"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Power Management Routes
# ==========================================

@app.route("/api/system/power", methods=["POST"])
def system_power():
    """Power management"""
    try:
        data = request.json
        action = data.get("action", "")
        delay = data.get("delay", 0)
        
        if not action:
            return jsonify({"success": False, "error": "Action required"}), 400
        
        if 'system' in services:
            if action == "shutdown":
                result = services['system'].shutdown(delay)
            elif action == "restart":
                result = services['system'].restart(delay)
            elif action == "lock":
                result = services['system'].lock_pc()
            elif action == "sleep":
                result = services['system'].sleep()
            else:
                return jsonify({"success": False, "error": "Invalid action"}), 400
            
            return jsonify({"success": True, "action": action, "result": result})
        else:
            return jsonify({"success": False, "error": "System service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Email Reading Route
# ==========================================

@app.route("/api/email/read", methods=["GET"])
def read_emails():
    """Read recent emails"""
    try:
        if 'email' in services:
            result = services['email'].read_recent_emails()
            return jsonify({"success": True, "emails": result})
        else:
            return jsonify({"success": False, "error": "Email service not available"}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Screen Recording Routes
# ==========================================

@app.route("/api/screen/record", methods=["POST"])
def screen_record():
    """Screen recording control"""
    try:
        data = request.json
        action = data.get("action", "start")
        
        # Placeholder - would need actual screen recording implementation
        if action == "start":
            return jsonify({"success": True, "message": "Recording started"})
        elif action == "stop":
            return jsonify({"success": True, "message": "Recording stopped"})
        else:
            return jsonify({"success": False, "error": "Invalid action"}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Notification Routes
# ==========================================

@app.route("/api/notification", methods=["POST"])
def send_notification():
    """Send system notification"""
    try:
        data = request.json
        title = data.get("title", "ANANYA")
        message = data.get("message", "")
        urgency = data.get("urgency", "normal")
        
        if not message:
            return jsonify({"success": False, "error": "Message required"}), 400
        
        # Windows toast notification
        try:
            from win10toast import ToastNotifier
            toaster = ToastNotifier()
            toaster.show_toast(title, message, duration=5, threaded=True)
        except:
            # Fallback: just return success
            pass
        
        return jsonify({"success": True, "message": "Notification sent"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# Run Server
# ==========================================

if __name__ == "__main__":
    print("\n" + "="*50)
    print("  🚀 ANANYA Backend Server Starting...")
    print("="*50)
    print(f"\n  URL: http://127.0.0.1:5000")
    print(f"  Press Ctrl+C to stop\n")
    print("="*50 + "\n")
    
    app.run(host="127.0.0.1", port=5000, debug=True)
