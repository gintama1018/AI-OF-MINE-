from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from pathlib import Path
import sys
import psutil
import os

# Add services to path
sys.path.append(str(Path(__file__).parent.parent))

# Import services
try:
    from services.ai.gemini_assistant import GeminiAssistant
    from services.music.spotify_automation import SpotifyAutomation
    from services.browser.browser_automation import BrowserAutomation
    from services.files.file_manager import FileManager
    from services.system.system_control import SystemControl
    from services.email.gmail_automation import GmailAutomation
    from services.social.social_automation import SocialAutomation
    from services.automation.code_executor import CodeExecutor
    from services.automation.app_control import ApplicationController
    from services.apps.app_writer import AppWriter
except ImportError as e:
    print(f"⚠️ Warning: Could not import service: {e}")

app = Flask(__name__)
CORS(app)  # Enable CORS for Electron app

# Initialize services
services = {}

def init_services():
    """Initialize all services"""
    try:
        services['ai'] = GeminiAssistant()
        print("✅ Gemini AI initialized")
    except Exception as e:
        print(f"⚠️ Gemini AI failed: {e}")
    
    try:
        services['spotify'] = SpotifyAutomation()
        print("✅ Spotify initialized")
    except Exception as e:
        print(f"⚠️ Spotify failed: {e}")
    
    try:
        services['browser'] = BrowserAutomation()
        print("✅ Browser automation initialized")
    except Exception as e:
        print(f"⚠️ Browser failed: {e}")
    
    try:
        services['files'] = FileManager()
        print("✅ File manager initialized")
    except Exception as e:
        print(f"⚠️ File manager failed: {e}")
    
    try:
        services['system'] = SystemControl()
        print("✅ System control initialized")
    except Exception as e:
        print(f"⚠️ System control failed: {e}")
    
    try:
        services['email'] = GmailAutomation()
        print("✅ Gmail initialized")
    except Exception as e:
        print(f"⚠️ Gmail failed: {e}")
    
    try:
        services['social'] = SocialAutomation()
        print("✅ Social automation initialized")
    except Exception as e:
        print(f"⚠️ Social failed: {e}")
    
    try:
        services['code'] = CodeExecutor()
        print("✅ Code executor initialized")
    except Exception as e:
        print(f"⚠️ Code executor failed: {e}")
    
    try:
        services['app_control'] = ApplicationController()
        print("✅ App control initialized")
    except Exception as e:
        print(f"⚠️ App control failed: {e}")
    
    try:
        services['app_writer'] = AppWriter()
        print("✅ App writer initialized")
    except Exception as e:
        print(f"⚠️ App writer failed: {e}")

# Routes
@app.route("/")
def index():
    return jsonify({
        "message": "ANANYA Desktop Mate Backend",
        "status": "running",
        "services": list(services.keys())
    })

@app.route("/api/stats")
def get_stats():
    """Get system statistics"""
    try:
        cpu = psutil.cpu_percent(interval=0.5)
        ram = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        return jsonify({
            "cpu": f"{cpu:.1f}%",
            "ram": f"{ram.used / (1024**3):.1f}GB",
            "ram_percent": f"{ram.percent:.1f}%",
            "disk": f"{disk.percent:.1f}%"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/ai/chat", methods=['POST'])
def ai_chat():
    """Chat with AI"""
    try:
        data = request.json
        message = data.get('message', '')
        
        if 'ai' not in services:
            return jsonify({"error": "AI service not available"}), 503
        
        response = services['ai'].chat(message)
        return jsonify({"response": response})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/voice", methods=['POST'])
def voice_command():
    """Process voice command"""
    try:
        data = request.json
        command = data.get('command', '')
        
        if 'ai' not in services:
            return jsonify({"error": "AI service not available"}), 503
        
        # Process command with AI
        response = services['ai'].process_command(command)
        return jsonify({"response": response})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/music", methods=['POST'])
def music_control():
    """Control Spotify"""
    try:
        data = request.json
        action = data.get('action', '')
        query = data.get('query', '')
        
        if 'spotify' not in services:
            return jsonify({"error": "Spotify service not available"}), 503
        
        spotify = services['spotify']
        
        if action == 'play':
            result = spotify.play_song(query)
        elif action == 'pause':
            result = spotify.pause()
        elif action == 'resume':
            result = spotify.resume()
        elif action == 'next':
            result = spotify.next_track()
        elif action == 'previous':
            result = spotify.previous_track()
        elif action == 'volume':
            volume = data.get('volume', 50)
            result = spotify.set_volume(volume)
        else:
            return jsonify({"error": "Invalid action"}), 400
        
        return jsonify({"success": True, "result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/whatsapp", methods=['POST'])
def whatsapp_send():
    """Send WhatsApp message"""
    try:
        data = request.json
        contact = data.get('contact', '')
        message = data.get('message', '')
        
        if 'social' not in services:
            return jsonify({"error": "Social service not available"}), 503
        
        result = services['social'].send_whatsapp_message(contact, message)
        return jsonify({"success": True, "result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/files", methods=['POST'])
def file_operation():
    """File operations"""
    try:
        data = request.json
        operation = data.get('operation', '')
        
        if 'files' not in services:
            return jsonify({"error": "File service not available"}), 503
        
        file_mgr = services['files']
        
        if operation == 'search':
            query = data.get('query', '')
            files = file_mgr.search_files(query)
            return jsonify({"success": True, "files": files})
        elif operation == 'open':
            path = data.get('path', '')
            result = file_mgr.open_file(path)
            return jsonify({"success": True, "result": result})
        elif operation == 'create':
            path = data.get('path', '')
            content = data.get('content', '')
            result = file_mgr.create_file(path, content)
            return jsonify({"success": True, "result": result})
        else:
            return jsonify({"error": "Invalid operation"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/code/execute", methods=['POST'])
def execute_code():
    """Execute code"""
    try:
        data = request.json
        code = data.get('code', '')
        language = data.get('language', 'python')
        
        if 'code' not in services:
            return jsonify({"error": "Code executor not available"}), 503
        
        result = services['code'].execute(code, language)
        return jsonify({"success": True, "output": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/system", methods=['POST'])
def system_control():
    """System control"""
    try:
        data = request.json
        action = data.get('action', '')
        
        if 'system' not in services:
            return jsonify({"error": "System service not available"}), 503
        
        sys_ctrl = services['system']
        
        if action == 'shutdown':
            result = sys_ctrl.shutdown()
        elif action == 'restart':
            result = sys_ctrl.restart()
        elif action == 'sleep':
            result = sys_ctrl.sleep()
        elif action == 'lock':
            result = sys_ctrl.lock()
        else:
            return jsonify({"error": "Invalid action"}), 400
        
        return jsonify({"success": True, "result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/email", methods=['POST'])
def email_operation():
    """Email operations"""
    try:
        data = request.json
        action = data.get('action', '')
        
        if 'email' not in services:
            return jsonify({"error": "Email service not available"}), 503
        
        email = services['email']
        
        if action == 'send':
            to = data.get('to', '')
            subject = data.get('subject', '')
            body = data.get('body', '')
            result = email.send_email(to, subject, body)
        elif action == 'read':
            limit = data.get('limit', 10)
            result = email.read_emails(limit)
        else:
            return jsonify({"error": "Invalid action"}), 400
        
        return jsonify({"success": True, "result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/browser", methods=['POST'])
def browser_control():
    """Browser automation"""
    try:
        data = request.json
        action = data.get('action', '')
        
        if 'browser' not in services:
            return jsonify({"error": "Browser service not available"}), 503
        
        browser = services['browser']
        
        if action == 'open':
            url = data.get('url', '')
            result = browser.open_url(url)
        elif action == 'search':
            query = data.get('query', '')
            result = browser.google_search(query)
        else:
            return jsonify({"error": "Invalid action"}), 400
        
        return jsonify({"success": True, "result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/app/launch", methods=['POST'])
def launch_app():
    """Launch an application"""
    try:
        data = request.json
        app_name = data.get('app', '')
        
        if 'app_control' not in services:
            return jsonify({"error": "App control not available"}), 503
        
        result = services['app_control'].launch_by_name(app_name)
        return jsonify({"success": result, "message": f"Launched {app_name}" if result else f"Failed to launch {app_name}"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/app/close", methods=['POST'])
def close_app():
    """Close an application"""
    try:
        data = request.json
        app_name = data.get('app', '')
        force = data.get('force', False)
        
        if 'app_control' not in services:
            return jsonify({"error": "App control not available"}), 503
        
        result = services['app_control'].close_app(app_name, force)
        return jsonify({"success": result, "message": f"Closed {app_name}" if result else f"Failed to close {app_name}"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/app/list", methods=['GET'])
def list_apps():
    """List running applications"""
    try:
        if 'app_control' not in services:
            return jsonify({"error": "App control not available"}), 503
        
        apps = services['app_control'].get_running_apps()
        app_list = [{"name": app.name, "pid": app.pid, "title": app.window_title} for app in apps]
        return jsonify({"success": True, "apps": app_list})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/system/volume", methods=['POST'])
def volume_control():
    """Control system volume"""
    try:
        data = request.json
        action = data.get('action', '')
        
        if 'system' not in services:
            return jsonify({"error": "System service not available"}), 503
        
        sys_ctrl = services['system']
        
        if action == 'increase':
            amount = data.get('amount', 10)
            result = sys_ctrl.increase_volume(amount)
        elif action == 'decrease':
            amount = data.get('amount', 10)
            result = sys_ctrl.decrease_volume(amount)
        elif action == 'mute':
            result = sys_ctrl.mute_volume()
        elif action == 'set':
            level = data.get('level', 50)
            result = sys_ctrl.set_volume(level)
        else:
            return jsonify({"error": "Invalid action"}), 400
        
        return jsonify({"success": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/system/screenshot", methods=['POST'])
def take_screenshot():
    """Take a screenshot"""
    try:
        data = request.json
        filename = data.get('filename', None)
        
        if 'system' not in services:
            return jsonify({"error": "System service not available"}), 503
        
        result = services['system'].take_screenshot(filename)
        return jsonify({"success": True, "path": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/app/write", methods=['POST'])
def write_to_app():
    """Write text to active application"""
    try:
        data = request.json
        text = data.get('text', '')
        app = data.get('app', 'notepad')  # Default to notepad
        
        if 'app_writer' not in services:
            return jsonify({"error": "App writer not available"}), 503
        
        writer = services['app_writer']
        
        # Open app if specified
        if app == 'notepad':
            writer.open_notepad()
        elif app == 'vscode':
            writer.open_vscode()
        
        # Write text
        result = writer.type_text(text)
        return jsonify({"success": result, "message": f"Typed text into {app}"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    print("🚀 Starting ANANYA Desktop Mate Backend...")
    print("📡 Initializing services...")
    init_services()
    print(f"✅ {len(services)} services ready")
    print("🌐 Server running at: http://localhost:5000")
    print("🖥️ Start Desktop Mate: npm start")
    app.run(host="0.0.0.0", port=5000, debug=True)
