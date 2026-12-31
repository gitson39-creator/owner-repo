import http.server,os
os.chdir('/tmp/claude-0/s/020109963714/scratchpad/willa/str')
class H(http.server.SimpleHTTPRequestHandler):
  def do_GET(s):
    if s.path=='/ramka':
      b=b'<!DOCTYPE html><body style="margin:0"><iframe src="/index.html" sandbox="allow-scripts allow-same-origin" style="border:0;width:100vw;height:100vh"></iframe>';s.send_response(200);s.send_header('content-type','text/html');s.send_header('content-length',str(len(b)));http.server.BaseHTTPRequestHandler.end_headers(s);s.wfile.write(b);return
    super().do_GET()
  def end_headers(s):
    s.send_header('Content-Security-Policy',"default-src 'none'; script-src 'self' 'unsafe-inline' blob: https://cdn.jsdelivr.net/npm/; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src data: https://fonts.gstatic.com; img-src 'self' data: blob:; connect-src 'self' data: blob:; worker-src 'self' blob:")
    if s.path.endswith(('.bin','.hdr')):s.send_header('Content-Disposition','attachment')
    super().end_headers()
  def log_message(s,*a):pass
http.server.ThreadingHTTPServer(('127.0.0.1',8791),H).serve_forever()
