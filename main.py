"""Serve Lili Curling Club locally."""
import http.server, functools
if __name__=="__main__":
    http.server.HTTPServer(("127.0.0.1",8000),functools.partial(http.server.SimpleHTTPRequestHandler,directory=".")).serve_forever()
