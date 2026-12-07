"""Loopback-only practice server. No mail, integrations or persistent records."""
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
import re
from urllib.parse import parse_qs, urlsplit

TITLE = 'Studio Fit Checklist'
ASSET = '''<h1>Studio Fit Checklist</h1>
<p>For independent fitness studio owners reviewing a website before changing it.
Open the mobile view of a site you own or are authorized to review. Mark each
item Clear, Needs work or Not checked, and note what you actually saw.</p>
<ol>
<li>Find the class type, location and level on the first screen. Can a new visitor tell if the studio fits?</li>
<li>Open the class timetable. Can you find a current class time without guessing?</li>
<li>Locate the next step and its price or pricing path. Does the link reach the expected destination?</li>
<li>Use the keyboard to reach the enquiry control. Is its purpose and focus visible?</li>
<li>Check the contact or booking confirmation using a test route you control. Is the next step clear?</li>
</ol><p>Choose one unclear item, record the exact page and device, and write a change you can retest.</p>'''


def page(title, body):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<style>body{{font:1.05rem/1.55 system-ui;margin:0;background:#fff;color:#162635}}main{{max-width:42rem;padding:1rem;margin:auto}}input,button{{font:inherit}}input[type=email]{{display:block;box-sizing:border-box;width:100%;max-width:24rem;padding:.5rem}}button{{padding:.5rem .75rem}}a{{color:#174c92}}:focus-visible{{outline:3px solid #874100;outline-offset:3px}}</style>
</head><body><main>{body}</main></body></html>'''


def landing(value='', chosen=False, invalid=False):
    error = '<p id="email-error" role="alert">Enter a fictional address such as learner@example.test.</p>' if invalid else ''
    state = ' aria-invalid="true" aria-describedby="email-error"' if invalid else ''
    return page(TITLE, f'''<h1>Find the next improvement for your fitness studio website</h1>
<p>Use the Studio Fit Checklist to review five parts of your visitor journey and leave with one change to retest.</p>
<p>Local practice only. Enter a fictional <code>@example.test</code> address; no email is sent. Open the checklist immediately after acceptance.</p>
{error}<form action="/request" method="post"><label for="email">Fictional email address (required)</label>
<input id="email" name="email" type="email" value="{escape(value, quote=True)}" required{state}>
<p><label><input name="marketing" type="checkbox" value="selected"{' checked' if chosen else ''}> I choose optional marketing in this simulation</label></p>
<button type="submit">Get the Studio Fit Checklist</button></form>''')


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass  # No request URLs or form values in the console log.

    def html(self, code, text):
        body = text.encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == '/':
            self.html(200, landing())
        elif path == '/checklist':
            self.html(200, page(TITLE, ASSET))
        elif path == '/received':
            self.html(200, page('Checklist access', '<h1>Open the Studio Fit Checklist</h1><p><a href="/checklist">Open the five-item checklist</a></p><p>No email was sent. Optional marketing is not activated by this exercise.</p>'))
        else:
            self.html(404, page('Not found', '<h1>Page not found</h1><p><a href="/">Return to the request page</a></p>'))

    def do_POST(self):
        if self.path != '/request':
            self.html(404, page('Not found', '<h1>Page not found</h1>'))
            return
        size = self.headers.get('Content-Length', '')
        if not size.isdigit() or not 1 <= int(size) <= 2048 or self.headers.get_content_type() != 'application/x-www-form-urlencoded':
            self.html(400, page('Invalid request', '<h1>Invalid practice request</h1>'))
            return
        try:
            fields = parse_qs(self.rfile.read(int(size)).decode('utf-8'), keep_blank_values=True, max_num_fields=4)
        except (ValueError, UnicodeError):
            self.html(400, page('Invalid request', '<h1>Invalid practice request</h1>'))
            return
        emails = fields.get('email', [])
        chosen = fields.get('marketing') == ['selected']
        value = emails[0].strip() if len(emails) == 1 else ''
        if not re.fullmatch(r'[a-zA-Z0-9._+-]{1,64}@example\.test', value, re.IGNORECASE):
            self.html(422, landing(value if value.lower().endswith('@example.test') else '', chosen, True))
            return
        # A marker is a count of accepted attempts, never a contact, visit or consent record.
        self.server.accepted_attempts += 1
        self.send_response(303)
        self.send_header('Location', '/received')
        self.send_header('Content-Length', '0')
        self.end_headers()


def new_server(port):
    server = HTTPServer(('127.0.0.1', port), Handler)
    server.accepted_attempts = 0
    return server


if __name__ == '__main__':
    with new_server(8765) as server:
        print('Practice page: http://127.0.0.1:8765/ (Ctrl+C to stop; no email).', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        print(f'Accepted practice attempts: {server.accepted_attempts} (not unique leads).')
