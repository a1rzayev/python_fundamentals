# http.server - library for working with http request-response
# HTTPServer - class for application server
# BaseHTTPRequestHandler - class for handling requests from client and handle the responses
from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/": # main route(link)
            with open("./index.html", "rb") as file: # rb - reading binary
                content = file.read()
            # headers - information blocks(key:value) containing
            # in requests or responses to give additional
            # information about workflow
            self.send_response(200) # OK
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(content)
        else: 
            self.send_response(404) # Not Found
            self.end_headers()
            # wfile - sending reponse content
            # b - binary
            self.wfile.write(b"Page not found") 

server = HTTPServer(
    ("localhost", 8000), # webserver ip(location) and port
    MyHandler
)

server.serve_forever() # it will work until something brokes