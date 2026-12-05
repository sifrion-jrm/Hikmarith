#!/usr/bin/env python3
"""Publish a JSON snapshot for the browser dashboard. Public API only."""
import json, re, subprocess, time
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from update_progress import first_dates, parts, valid

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/dashboard-data.json'
HANDLE = 'EtherealMashfe'
TZ = timezone(timedelta(hours=6))

def api(method, **params):
    # Codeforces permits anonymous public requests; space requests apart.
    time.sleep(2.1)
    request = Request('https://codeforces.com/api/' + method + '?' + urlencode(params),
                      headers={'User-Agent': 'Hikmarith-Dashboard/1.0'})
    with urlopen(request, timeout=25) as response:
        payload = json.loads(response.read(35_000_000))
    if payload.get('status') != 'OK':
        raise RuntimeError(payload.get('comment', 'Codeforces request failed'))
    return payload['result']

def stamp():
    return datetime.now(timezone.utc).isoformat()

def key(problem):
    if isinstance(problem.get('contestId'), int) and problem.get('index'):
        return str(problem['contestId']) + str(problem['index'])
    return None

def fetch_cf():
    profile = api('user.info', handles=HANDLE)[0]
    history = api('user.rating', handle=HANDLE)
    submissions = []
    offset = 1
    # Full public history, bounded to avoid runaway jobs. Expose truncation.
    cap = 10000
    while len(submissions) < cap:
        size = min(1000, cap-len(submissions))
        page = api('user.status', handle=HANDLE, **{'from': offset, 'count': size})
        submissions.extend(page)
        offset += len(page)
        if len(page) < size:
            break
    unique_subs = {s['id']:s for s in submissions if 'id' in s}
    solved = {}
    for s in sorted(unique_subs.values(), key=lambda x:x['creationTimeSeconds']):
        p = s.get('problem', {})
        pid = key(p)
        if s.get('verdict') != 'OK' or not pid or pid in solved:
            continue
        day = datetime.fromtimestamp(s['creationTimeSeconds'], TZ).date().isoformat()
        solved[pid] = dict(id=pid, contestId=p['contestId'], index=p['index'],
                           name=p.get('name', pid), rating=p.get('rating'), tags=p.get('tags', []),
                           date=day)
    recent = []
    for s in sorted(unique_subs.values(), key=lambda x:x['creationTimeSeconds'], reverse=True)[:30]:
        p = s.get('problem', {})
        recent.append(dict(id=s['id'], contestId=p.get('contestId'), index=p.get('index'),
                           name=p.get('name', 'Unknown'), verdict=s.get('verdict', 'TESTING'),
                           time=s['creationTimeSeconds']))
    return dict(updatedAt=stamp(), profile={k:profile.get(k) for k in ('handle','rating','maxRating','rank','maxRank')},
                history=[{k:x[k] for k in ('contestId','contestName','ratingUpdateTimeSeconds','oldRating','newRating','rank')} for x in history],
                solved=list(solved.values()), submissions=len(unique_subs), truncated=len(submissions)>=cap,
                recent=recent)

def main():
    try:
        previous = json.loads(OUT.read_text())
    except (OSError, ValueError):
        previous = {}
    cfg = json.loads((ROOT/'tools/archive_config.json').read_text())
    meta = json.loads((ROOT/'tools/problem_metadata.json').read_text())
    dates = first_dates()
    archive = []
    for folder in sorted(ROOT.iterdir()):
        if not folder.is_dir() or not re.fullmatch(r'[0-9]+', folder.name):
            continue
        for f in sorted(folder.rglob('*.cpp')):
            if not f.is_file() or any(x.startswith('.') or x in {'build','bin'} for x in f.relative_to(folder).parts):
                continue
            path = f.relative_to(ROOT).as_posix()
            p = meta.get(path)
            if not valid(p) or p.get('rating') != int(folder.name):
                p = {}
            archive.append(dict(path=path, rating=int(folder.name), name=p.get('name',parts(f.stem)[2]),
                                id=key(p), contestId=p.get('contestId'), index=p.get('index'),
                                tags=p.get('tags',[]), date=dates[path].isoformat() if path in dates else None))
    archive.sort(key=lambda p:(p['rating'], p['contestId'] is None, p['contestId'] or 0,p['index'] or '',p['name'].lower()))
    cf = previous.get('codeforces')
    error = None
    try:
        cf = fetch_cf()
    except Exception as exc:
        error = 'Codeforces sync failed; showing last successful snapshot if available.'
        print(error, str(exc)[:300])
    result = dict(version=1, archiveUpdatedAt=stamp(), archive=archive, config=cfg,
                  handle=HANDLE, codeforces=cf, cfError=error)
    OUT.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Exported {len(archive)} archive files; Codeforces snapshot: {bool(cf)}')

if __name__ == '__main__':
    main()
