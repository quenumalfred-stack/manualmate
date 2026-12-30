"""Run: python3 server.py. Bound to loopback by default."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import argparse
import json
import os
import urllib.error
from rag import Engine, ROOT

# Reuse an existing workspace key in memory; never copy it into this repository.
def load_env(path):
    if path.is_file():
        for line in path.read_text().splitlines():
            if line.strip() and not line.lstrip().startswith('#') and '=' in line:
                name, value = line.split('=',1)
                if name.strip() in ('OPENAI_API_KEY','OPENAI_MODEL'):
                    os.environ.setdefault(name.strip(),value.strip().strip('\"\''))

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(ROOT/'static'),**kwargs)
    def log_message(self, *_): pass
    def do_GET(self):
        if self.path == '/api/status':
            return self.respond(200, {'openai_available':bool(os.environ.get('OPENAI_API_KEY')), 'document': self.server.source, 'chunks':len(self.server.engine.chunks)})
        return super().do_GET()
    def respond(self,code,payload):
        body=json.dumps(payload).encode()
        self.send_response(code)
        self.send_header('Content-Type','application/json')
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.end_headers()
        self.wfile.write(body)
    def do_POST(self):
        if self.path != '/api/ask': return self.respond(404, {'error':'Not found.'})
        # This is a local development app, not an unauthenticated public API.
        origin=self.headers.get('Origin')
        if origin and origin != 'http://' + self.headers.get('Host',''):
            return self.respond(403, {'error':'Cross-origin requests are disabled.'})
        try:
            length=int(self.headers.get('Content-Length','0'))
            if not 0 < length <= 10000: raise ValueError('Invalid request size.')
            data=json.loads(self.rfile.read(length))
            question=data.get('question','')
            if not isinstance(question,str) or not 3 <= len(question.strip()) <= 1500:
                raise ValueError('Enter a question between 3 and 1500 characters.')
            return self.respond(200,self.server.engine.ask(question.strip(),data.get('mode','demo')))
        except (ValueError,TypeError,AttributeError) as exc:
            return self.respond(400,{'error':str(exc) if isinstance(exc,ValueError) else 'Invalid request.'})
        except urllib.error.HTTPError as exc:
            return self.respond(502,{'error':f'OpenAI returned HTTP {exc.code}. Check your key, model access, and billing.'})
        except (urllib.error.URLError,TimeoutError):
            return self.respond(502,{'error':'Could not reach OpenAI. Check connectivity and try again.'})
        except Exception:
            return self.respond(500,{'error':'Unable to answer. Check the local server configuration.'})

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--manual',type=Path,default=ROOT/'data/demo-manual.html')
    parser.add_argument('--env-file',type=Path,default=ROOT/'.env.local')
    parser.add_argument('--port',type=int,default=8000)
    args=parser.parse_args()
    load_env(args.env_file)
    server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler)
    server.engine=Engine(args.manual.read_text(),args.manual.name)
    server.source=args.manual.name
    print(f'ManualMate running at http://127.0.0.1:{args.port}',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: server.server_close()
