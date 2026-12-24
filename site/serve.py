# python3 site/serve.py [port]   the public pages alone, without the app: /placements -> public/site/placements.html
import http.server, os, sys
D = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + '/../public')
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a): super().__init__(*a, directory=D)
    def log_message(s, *a): pass
    def end_headers(s): s.send_header('Cache-Control', 'no-store'); super().end_headers()
    def translate_path(s, p): q = p.split('?')[0].split('#')[0].strip('/') or 'index'; f = f'{D}/site/{q}.html'; return f if os.path.exists(f) else super().translate_path(p)
class Srv(http.server.ThreadingHTTPServer): request_queue_size = 256; daemon_threads = True
H.protocol_version = 'HTTP/1.1'
Srv(('127.0.0.1', int(sys.argv[1]) if len(sys.argv) > 1 else 4330), H).serve_forever()
