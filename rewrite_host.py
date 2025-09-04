from mitmproxy import http

CURRENT_REFERER = '<Here you must put the url of the locally started application - http://localhost:4200/ for example>'
RECORDED_APPLICATION_HOST = '<Here you must put the host of the recorder application>'
CURRENT_APPLICATION_HOST = '<Here you must put the host which local started application tries to access>'

def request(flow: http.HTTPFlow):
    if flow.request.method == 'OPTIONS':
        flow.response = http.Response.make(
            200,
            b'',
            {
                'Acess-Control-Allow-Origin': '*',
                'Acess-Control-Allow-Methods': 'GET,POST,OPTIONS',
                'Acess-Control-Allow-Headers': '*'
            }
        )

    if flow.request.pretty_host == CURRENT_APPLICATION_HOST:
        flow.request.host = RECORDED_APPLICATION_HOST
        flow.request.scheme = 'https'

    if 'referer' in flow.request.headers and flow.request.headers['referer'] == CURRENT_REFERER:
        flow.request.headers['referer'] = f'https://{RECORDED_APPLICATION_HOST}/'

def response(flow: http.HTTPFlow):
    if 'access-control-allow-origin' in flow.response.headers:
        flow.response.headers['access-control-allow-origin'] = '*'
