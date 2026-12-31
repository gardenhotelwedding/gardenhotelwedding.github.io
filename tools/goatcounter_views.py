"""GoatCounter(mobile-thanks) 날짜별 조회수 → CSV (date,new,again,me).

사용: python3 tools/goatcounter_views.py > views.csv
- new   : 처음 온 사람 (경로 /)
- again : 같은 사람이 다시 본 횟수 (경로 /again-2, /again-3 …)
- me    : 내 기기에서 본 것 (경로 /me, 주소 끝 #me 로 한 번 열어 표시한 브라우저)
API 키는 세션 환경의 네트워크 비밀값으로 붙는다. 여기에는 키를 두지 않는다.
"""
import collections, datetime, json, sys, urllib.request

BASE = 'https://mobile-thanks.goatcounter.com/api/v0'
START = '2026-12-30'

def get(path):
    req = urllib.request.Request(BASE + path, headers={'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req))

end = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=1)).strftime('%Y-%m-%d')
data = get(f'/stats/hits?start={START}T00:00:00Z&end={end}T23:59:59Z&limit=100&daily=true')
days = collections.defaultdict(lambda: {'new': 0, 'again': 0, 'me': 0})
for h in data['hits']:
    p = h['path']
    kind = 'me' if p == '/me' else 'again' if p.startswith('/again') else 'new'
    for s in h['stats']:
        days[s['day']][kind] += s['daily']
today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=9)).strftime('%Y-%m-%d')   # 한국 날짜
print('date,new,again,me')
d = datetime.date.fromisoformat(START)
while d.isoformat() <= today:
    r = days[d.isoformat()]
    print(f"{d.isoformat()},{r['new']},{r['again']},{r['me']}")
    d += datetime.timedelta(days=1)
