#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Simple CGI Server for Windows
Runs the CGI script locally for testing
"""

import http.server
import socketserver
import os
import sys
from urllib.parse import urlparse, parse_qs

class CGIRequestHandler(http.server.CGIHTTPRequestHandler):
    cgi_directories = ["/cgi-bin"]
    
    def is_cgi(self):
        # Enable CGI for .py files in cgi-bin
        return self.path.startswith('/cgi-bin/')

# Create cgi-bin directory and copy script
os.makedirs("cgi-bin", exist_ok=True)

# Read the CGI script and write to cgi-bin
with open("cgi_app.py", "r", encoding="utf-8") as f:
    content = f.read()

with open("cgi-bin/cgi_app.py", "w", encoding="utf-8") as f:
    f.write(content)

# Make it executable (for Unix-like, but we're on Windows)
os.chmod("cgi-bin/cgi_app.py", 0o755)

PORT = 8001
handler = CGIRequestHandler
httpd = socketserver.TCPServer(("", PORT), handler)

print(f"CGI server running at http://localhost:{PORT}")
print(f"CGI script available at http://localhost:{PORT}/cgi-bin/cgi_app.py")
print("Press Ctrl+C to stop the server")

try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
    httpd.shutdown()
