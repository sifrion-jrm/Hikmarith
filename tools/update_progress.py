#!/usr/bin/env python3
"""Generate archive dashboards without renaming, executing or editing solutions."""
import argparse, json, re, subprocess, sys, unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen, Request
from xml.sax.saxutils import escape as xml

ROOT = Path(__file__).resolve().parents[1]
START, END = '<!-- ARCHIVE:START -->', '<!-- ARCHIVE:END -->'
TZ = timezone(timedelta(hours=6))

def write(path, text):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text(encoding='utf-8') != text:
        path.write_text(text, encoding='utf-8')

def md(text):
    return str(text).replace('\\','\\\\').replace('|','\\|').replace('[','\\[').replace(']','\\]').replace('<','&lt;').replace('>','&gt;').replace('\n',' ')

def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFKC', s).casefold() if c.isalnum())

def parts(stem):
    m = re.match(r'^(?:(\d+)?([A-Z][0-9]*))[_ -]+(.+)$', stem)
    return (m[1], m[2], m[3].replace('_',' ')) if m else (None,None,stem.replace('_',' '))

def problem_id(p):
    return f"{p['contestId']}{p['index']}"

def valid(p):
    return isinstance(p, dict) and isinstance(p.get('contestId'), int) and isinstance(p.get('index'),str) and isinstance(p.get('name'),str) and isinstance(p.get('tags'),list)

def online_catalog():
    try:
        req=Request('https://codeforces.com/api/problemset.problems',headers={'User-Agent':'Hikmarith-Archive/1.0'})
        with urlopen(req,timeout=20) as r:
            data=json.loads(r.read(40_000_000))
        if data.get('status') != 'OK': raise ValueError('API status not OK')
        return [p for p in data['result']['problems'] if valid(p)]
    except Exception as e:
        print(f'Codeforces unavailable; using saved matches: {e}',file=sys.stderr)
        return None

def first_dates():
    # First addition at the current path in main history (not the solve date).
    try:
        raw=subprocess.check_output(['git','log','--reverse','--diff-filter=A','--format=%x1e%aI','--name-only','-z','--','*.cpp'],cwd=ROOT).decode('utf-8',errors='replace')
    except (OSError,subprocess.CalledProcessError):
        return {}
    result={}
    for block in raw.split('\x1e')[1:]:
        stamp,_,names=block.partition('\x00')
        try: day=datetime.fromisoformat(stamp.strip()).astimezone(TZ).date()
        except ValueError: continue
        for path in names.split('\x00'):
            path=path.lstrip('\n')
            if path.endswith('.cpp'): result.setdefault(path,day)
    return result

def marked(path, content, fallback=None):
    p=ROOT/path
    data=p.read_text(encoding='utf-8') if p.exists() else fallback
    if data is None: return
    if data.count(START)!=1 or data.count(END)!=1 or data.index(START)>=data.index(END):
        print(f'Skipping custom README without archive markers: {path}');return
    write(path,data[:data.index(START)]+START+'\n'+content.rstrip()+'\n'+data[data.index(END):])

def table(rows, prefix):
    out=['| # | Problem | Codeforces | Topics | Source |','| ---: | :--- | :--- | :--- | :--- |']
    for i,(rating,path,title,p,day) in enumerate(rows,1):
        ref=f"[{problem_id(p)}](https://codeforces.com/problemset/problem/{p['contestId']}/{quote(p['index'],safe='')})" if p else '—'
        tags=', '.join(md(t) for t in p['tags']) if p else 'Unmatched'
        out.append(f'| {i} | {md(title)} | {ref} | {tags} | [C++]({prefix}{quote(path,safe="/")}) |')
    return '\n'.join(out)

def longest(days):
    best=run=0;prev=None
    for d in sorted(days):
        run=run+1 if prev and d-prev==timedelta(days=1) else 1
        best=max(best,run);prev=d
    return best

def svg(rows, counts, ratings, goal, weekly_goal, today, daily, week, streak, best, tags):
    s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 660" role="img" aria-label="Hikmarith archive dashboard">', '<rect width="1000" height="660" rx="16" fill="#101C19"/>']
    def rect(x,y,w,h,c,rx=6):s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"/>')
    def text(x,y,t,size=16,color='#E4D5B2',weight=400):s.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{xml(str(t))}</text>')
    gold='#C9AF73';muted='#A5B4A9';panel='#1A2A24';track='#304238'
    text(32,42,'HIKMARITH  /  ARCHIVE INTELLIGENCE',19,gold,700);text(32,65,f'As of {today.isoformat()} · Bangladesh time · source files, not verdicts',13,muted)
    metrics=[('ARCHIVED',len(rows)),('RATINGS',len(counts)),('TOPICS',len(tags)),('STREAK',f'{streak}d')]
    for i,(label,val) in enumerate(metrics):
        x=32+i*238;rect(x,83,222,92,panel);text(x+15,108,label,12,gold,700);text(x+15,151,val,34,'#E4D5B2',700)
    rect(32,195,455,244,panel);rect(503,195,465,244,panel)
    text(50,221,'RATING PROGRESS',15,gold,700);text(520,221,'TOPIC COVERAGE',15,gold,700)
    # Keep seven rows visible; full rating table in README.
    show=ratings[:7] if len(ratings)<=7 else sorted(ratings,key=lambda r:(not bool(counts[r]),r))[:7]
    for i,r in enumerate(show):
        y=246+i*25;text(50,y+11,r,13);rect(105,y,270,10,track);rect(105,y,270*min(counts[r]/goal,1),10,gold);text(390,y+11,f'{counts[r]}/{goal}',12,muted)
    top=tags.most_common(6); maximum=max([n for _,n in top] or [1])
    for i,(tag,n) in enumerate(top):
        y=250+i*28;text(520,y+11,tag[:23],13);rect(700,y,215,10,track);rect(700,y,215*n/maximum,10,'#80B49A');text(925,y+11,n,13,muted)
    if not top:text(520,265,'Awaiting matched problem metadata',13,muted)
    text(50,425,'50 per rating by default · full table below',12,muted) if goal==50 else text(50,425,f'{goal} per rating · full table below',12,muted)
    text(520,425,'A problem may have multiple tags',12,muted)
    rect(32,457,936,171,panel);text(50,484,'ARCHIVE ACTIVITY  /  LAST 28 DAYS',15,gold,700)
    text(50,509,f'This week: {week}/{weekly_goal}    ·    Best streak: {best} days    ·    Active days: {len(daily)}',14,muted)
    colors=['#304238','#41644D','#648C68','#91AE77',gold]
    for i in range(28):
        d=today-timedelta(days=27-i);n=daily[d];x=50+i*32
        s.append(f'<g><title>{d.isoformat()}: {n} new files</title><rect x="{x}" y="526" width="25" height="33" rx="4" fill="{colors[min(n,4)]}"/></g>')
        if i in (0,7,14,21):text(x,577,d.strftime('%d %b'),11,muted)
    text(50,605,'Less',11,muted)
    for i,c in enumerate(colors):rect(83+i*18,592,13,13,c,2)
    text(177,605,'More',11,muted);text(740,605,'WISDOM THROUGH LOGIC',12,gold,700)
    s.append('</svg>\n');return '\n'.join(s)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--online',action='store_true');args=ap.parse_args()
    cfg=json.loads((ROOT/'tools/archive_config.json').read_text());goal=max(1,int(cfg['target_per_rating']));weekly_goal=max(1,int(cfg['weekly_target']))
    cache=json.loads((ROOT/'tools/problem_metadata.json').read_text());catalog=online_catalog() if args.online else None
    lookup=defaultdict(list)
    if catalog is not None:
        for p in catalog:lookup[(p.get('rating'),p['index'],norm(p['name']))].append(p)
    dates=first_dates();rows=[];saved={}
    for folder in sorted(ROOT.iterdir()):
        if not folder.is_dir() or not re.fullmatch(r'[0-9]+',folder.name):continue
        rating=int(folder.name)
        for f in sorted(folder.rglob('*.cpp')):
            if not f.is_file() or any(x.startswith('.') or x in {'build','bin'} for x in f.relative_to(folder).parts):continue
            path=f.relative_to(ROOT).as_posix();contest,index,title=parts(f.stem);p=cache.get(path)
            if not valid(p) or p.get('rating')!=rating:p=None
            if catalog is not None:
                candidates=lookup[(rating,index,norm(title))] if index else [x for x in catalog if x.get('rating')==rating and norm(x['name'])==norm(title)]
                if contest:candidates=[x for x in candidates if str(x['contestId'])==contest]
                unique={problem_id(x):x for x in candidates}
                if len(unique)==1:p=next(iter(unique.values()))
                elif not p or problem_id(p) not in unique:p=None
            if p:saved[path]={k:p[k] for k in ('contestId','index','name','rating','tags')};title=p['name']
            rows.append((rating,path,title,p,dates.get(path)))
    rows.sort(key=lambda r:(r[0],r[3] is None,r[3]['contestId'] if r[3] else 0,r[3]['index'] if r[3] else '',r[2].casefold(),r[1]))
    counts=Counter(r[0] for r in rows); ratings=sorted(set(cfg['ratings'])|set(counts));tags=Counter(t for r in rows if r[3] for t in r[3]['tags']);daily=Counter(r[4] for r in rows if r[4]); today=datetime.now(TZ).date();monday=today-timedelta(days=today.weekday());week=sum(n for d,n in daily.items() if monday<=d<=today)
    current=today if daily.get(today) else today-timedelta(days=1);streak=0
    while daily.get(current):streak+=1;current-=timedelta(days=1)
    best=longest(daily);active_days=len(daily)
    lines=[f'**{len(rows)} archived files** · **{sum(bool(r[3]) for r in rows)} matched problems** · **{len(tags)} topics** · **{week}/{weekly_goal} files this week**','', '| Rating | Archived | Practice target | Browse |','| :--- | ---: | :--- | :--- |']
    for rating in ratings:
        n=counts[rating];filled=min(10,int(n/goal*10));bar='█'*filled+'░'*(10-filled);link=f'[{rating}/]({rating}/)' if (ROOT/str(rating)).is_dir() else '—'
        lines.append(f'| {rating} | {n} | `{bar}` {n}/{goal} | {link} |')
    marked('README.md','\n'.join(lines))
    index=['# Problem index','', '[Back to Hikmarith](../README.md) · [Explore topics](topics.md)','', 'Sorted by rating, then matched Codeforces ID, then name. Numbers in the first column are display-only.','']
    for rating in sorted(counts):
        group=[r for r in rows if r[0]==rating];block=table(group,'../');index.extend([f'## {rating}', '',block,'']);folder=ROOT/str(rating);fallback=f'[Hikmarith](../README.md) / Archive / {rating}\n\n# {rating} — Practice archive\n\n[Practice on Codeforces](https://codeforces.com/problemset?tags={rating}-{rating})\n\n{START}\n{END}\n';marked(f'{rating}/README.md',f'**{len(group)} archived files** · Target: {goal}\n\n'+block,fallback)
    write('docs/problem-index.md','\n'.join(index)+'\n')
    topic=['# Topic explorer','','[Back to Hikmarith](../README.md) · [Problem index](problem-index.md)','','Tags come from matched Codeforces problems. One file can appear under several topics.','', '| Topic | Files |','| :--- | ---: |']
    for tag,n in tags.most_common():topic.append(f'| {md(tag)} | {n} |')
    for tag in sorted(tags):topic.extend(['',f'## {md(tag)}','',table([r for r in rows if r[3] and tag in r[3]['tags']],'../')])
    unknown=[r for r in rows if not r[3]]
    if unknown:topic.extend(['','## Unmatched metadata','',table(unknown,'../')])
    write('docs/topics.md','\n'.join(topic)+'\n')
    activity=['# Archive activity','','[Back to Hikmarith](../README.md)','','Dates reflect first Git additions of files still in the archive (Bangladesh time), not actual solve dates. Renames can reset the date. Files without history are excluded.','',f'As of **{today}** · **{active_days}** active days · **{streak}** current streak (days) · **{best}** best streak (days) · **{week}/{weekly_goal}** this week · **{len(rows)-sum(daily.values())}** files without history.','','## Last eight weeks','','| Week starting (Monday) | Files added |','| :--- | ---: |']
    for i in range(8):
        start=monday-timedelta(weeks=i);activity.append(f'| {start} | {sum(n for d,n in daily.items() if start<=d<start+timedelta(days=7))} |')
    activity.extend(['','## Recent additions','','| First archived | Rating | Problem | Source |','| :--- | ---: | :--- | :--- |'])
    for rating,path,title,p,day in sorted((r for r in rows if r[4]),key=lambda r:(r[4],r[1]),reverse=True)[:20]:activity.append(f'| {day} | {rating} | {md(title)} | [C++](../{quote(path,safe="/")}) |')
    write('docs/activity.md','\n'.join(activity)+'\n')
    write('assets/dashboard.svg',svg(rows,counts,ratings,goal,weekly_goal,today,daily,week,streak,best,tags))
    write('tools/problem_metadata.json',json.dumps(saved,indent=2,ensure_ascii=False,sort_keys=True)+'\n')
    print(f'Indexed {len(rows)} files; matched {len(saved)}; history available for {sum(daily.values())}. No source files changed.')

if __name__=='__main__':main()
