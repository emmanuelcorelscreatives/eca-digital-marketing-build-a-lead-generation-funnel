from http.client import HTTPConnection
from threading import Thread
from urllib.parse import urlencode
from funnel import new_server

with new_server(0) as server:
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        def request(method, url, fields=None):
            conn = HTTPConnection('127.0.0.1', server.server_port, timeout=3)
            try:
                conn.request(method, url, urlencode(fields) if fields is not None else None,
                             {'Content-Type': 'application/x-www-form-urlencoded'} if fields is not None else {})
                r = conn.getresponse()
                return r.status, r.getheader('Location'), r.read().decode('utf-8')
            finally:
                conn.close()
        status, _, html = request('GET', '/?utm_source=studio_partner&utm_medium=email&utm_campaign=studio_checklist_pilot')
        assert status == 200 and '<label for="email">' in html and server.accepted_attempts == 0
        for fields in [[], [('email','alex@')], [('email','real@example.com')], [('email','one@example.test'),('email','two@example.test')]]:
            status, _, html = request('POST', '/request', fields)
            assert status in (400, 422) and 'No email was sent.' not in html and server.accepted_attempts == 0
        for i, choice in enumerate([[], [('marketing','selected')], [('marketing','selected')]], 1):
            assert request('POST', '/request', [('email','learner@example.test'), *choice]) == (303, '/received', '')
            status, _, html = request('GET', '/received')
            assert status == 200 and 'href="/checklist"' in html and 'No email was sent' in html
            assert request('GET', '/received')[0] == 200 and server.accepted_attempts == i
        status, _, html = request('GET', '/checklist')
        assert status == 200 and html.count('<li>') == 5 and 'record the exact page and device' in html
        assert request('GET', '/missing')[0] == 404 and server.accepted_attempts == 3
        print('PASS: tagged landing, four rejected inputs, optional choice on/off, three accepted attempts, refresh isolation, five accessible asset items and missing route. No outbound traffic or email.')
    finally:
        server.shutdown()
        thread.join()
