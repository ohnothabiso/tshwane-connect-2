import urllib.request
from urllib.error import HTTPError

try:
    print(urllib.request.urlopen('http://127.0.0.1:8001/noticeboard/').read().decode('utf-8')[:200])
except HTTPError as e:
    print(e.read().decode('utf-8'))
