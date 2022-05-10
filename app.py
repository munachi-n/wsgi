class WSGIApplication:
    def __init__(self):
        self.routes = {}
    
    def route(self, path):
        def decorator(func):
            self.routes[path] = func
            return func
        return decorator
    
    def __call__(self, environ, start_response):
        path = environ.get('PATH_INFO', '/')
        handler = self.routes.get(path, self.not_found)
        
        try:
            response = handler(environ)
            status = '200 OK'
            headers = [('Content-Type', 'text/html')]
        except Exception as e:
            response = str(e)
            status = '500 Internal Server Error'
            headers = [('Content-Type', 'text/plain')]
        
        start_response(status, headers)
        return [response.encode('utf-8')]
    
    def not_found(self, environ):
        return "404 Not Found"
    
    def run(self, host='0.0.0.0', port=8000):
        from wsgiref.simple_server import make_server
        print(f"WSGI app running on {host}:{port}")
        server = make_server(host, port, self)
        server.serve_forever()
