import json
import urllib.request as request
import urllib.error as error

url = 'http://127.0.0.1:8081/tasks/1'
headers = {'Content-Type': 'application/json'}
data = {'title': 'test task', 'description': 'desc', 'priority': 'MEDIUM', 'dueDate': None}
req = request.Request(url, method='POST', headers=headers, data=json.dumps(data).encode('utf-8'))
try:
    with request.urlopen(req) as res:
        print('STATUS', res.status)
        print(res.read().decode())
except error.HTTPError as e:
    print('ERROR', e.code)
    print(e.read().decode())
except Exception as e:
    print('EXC', e)
