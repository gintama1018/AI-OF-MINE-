"""
Simple HTTP Server for ANANYA UI
Serves the UI on http://localhost:8080
"""

import http.server
import socketserver
import os
import sys

PORT = 8081
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

def main():
    print("=" * 50)
    print("  ANANYA UI - Development Server")
    print("=" * 50)
    print(f"\n📁 Serving directory: {DIRECTORY}")
    print(f"🌐 Server running on: http://localhost:{PORT}")
    print(f"\n💡 Open in browser: http://localhost:{PORT}")
    print(f"⚠️  Make sure backend is running on http://127.0.0.1:5000")
    print("\n🛑 Press Ctrl+C to stop\n")
    
    try:
        with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n✓ Server stopped")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
