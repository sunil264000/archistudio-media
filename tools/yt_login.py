"""One-time YouTube login for the Archi Studio auto-uploader. Runs on the owner's own PC, standard Python only.

Download the client file from Google Cloud (client_secret_....json). It is found in Downloads or next to this script.
Your browser opens, you log in and choose the channel. The finished key goes to your clipboard:
paste it in GitHub as the secret YT_KEY. It is not printed and not saved anywhere.
"""
import glob, http.server, json, os, secrets, subprocess, sys, urllib.parse, urllib.request, webbrowser
H = os.path.dirname(os.path.abspath(__file__))
SCOPE = 'https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly'
def end(m): print('\n' + m); input('\nEnter dabao...'); sys.exit()
def main():
    f = [x for d in (H, os.path.join(os.path.expanduser('~'), 'Downloads')) for x in glob.glob(os.path.join(d, 'client_secret*.json')) if 'archi-studio-uploader' in open(x, encoding='utf8').read()]
    f.sort(key=os.path.getmtime)
    if not f: end('client_secret....json file Downloads mein ya isi folder mein nahi mili. Google Cloud se JSON download karo, phir dobara chalao.')
    c = json.load(open(f[-1], encoding='utf8')).get('installed')
    if not c: end('Ye file "Desktop app" wali nahi hai. Google Cloud mein Desktop app client banao.')
    state, got = secrets.token_urlsafe(24), {}
    class S(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(self.path).query))
            if q.get('state') == state: got.update(q)
            self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers()
            self.wfile.write('<h2>Ho gaya. Ye tab band karke black window dekho.</h2>'.encode())
        def log_message(self, *a): pass
    s = http.server.HTTPServer(('127.0.0.1', 0), S); back = f'http://127.0.0.1:{s.server_port}'
    webbrowser.open('https://accounts.google.com/o/oauth2/v2/auth?' + urllib.parse.urlencode(dict(client_id=c['client_id'], redirect_uri=back, response_type='code', scope=SCOPE, access_type='offline', prompt='consent', state=state)))
    print('Browser mein Google login karo aur channel "The Arch Studio" chuno...')
    while not got: s.handle_request()
    if 'code' not in got: end('Google ne mana kiya: ' + got.get('error', '?'))
    d = urllib.parse.urlencode(dict(code=got['code'], client_id=c['client_id'], client_secret=c['client_secret'], redirect_uri=back, grant_type='authorization_code')).encode()
    try: t = json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', d, 60))
    except Exception as e: end(f'Login poora nahi hua ({e}). Dobara chalao.')
    if 'refresh_token' not in t or 'youtube.upload' not in t.get('scope', ''): end('YouTube upload wala tick nahi laga tha. Dobara chalao aur dono permission par tick karo.')
    r = urllib.request.Request('https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true', headers={'Authorization': 'Bearer ' + t['access_token']})
    try: n = [x['snippet']['title'] for x in json.load(urllib.request.urlopen(r, timeout=60)).get('items', [])]
    except Exception: end('YouTube Data API v3 abhi ON nahi hai. Google Cloud mein Enable karo, 2 minute ruko, dobara chalao.')
    print('Channel:', n)
    if n != ['The Arch Studio']: end('Galat channel. Dobara chalao aur "The Arch Studio" chuno.')
    key = json.dumps(dict(client_id=c['client_id'], client_secret=c['client_secret'], refresh_token=t['refresh_token']))
    subprocess.run('clip' if os.name == 'nt' else ['pbcopy'], input=key.encode('ascii'), check=True)
    end('KEY COPY HO GAYI. GitHub mein naya secret banao: naam YT_KEY, value mein Ctrl+V. Kisi chat mein mat bhejna.')
if __name__ == '__main__': main()
