import http.server, socketserver, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    pass
with socketserver.TCPServer(('0.0.0.0',8080),H) as s:
    s.serve_forever()
