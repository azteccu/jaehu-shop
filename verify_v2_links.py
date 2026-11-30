import json, re, urllib.request, urllib.error, time

rows = []
for line in open('/workspace/work/jaehu-shop/links-v2.tsv', encoding='utf-8'):
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    p = line.split('|')
    if len(p) < 7:
        continue
    rows.append(p)

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

opener = urllib.request.build_opener(NoRedirect)

for p in rows:
    num, cat, name, price, link, pid, img = p[0], p[1], p[2], p[3], p[4], p[5], p[6]
    try:
        req = urllib.request.Request(link, headers={"User-Agent": UA})
        try:
            r = opener.open(req, timeout=25)
            code = r.status
            loc = r.headers.get('Location', '')
        except urllib.error.HTTPError as e:
            code = e.code
            loc = e.headers.get('Location', '')
        ok_tag = 'AF4813442' in loc
        ok_sub = 'jaehuinsect' in loc
        ok_pid = pid in loc
        imgs = '-'
        if img.startswith('http'):
            for cand in [img, img.replace('212x212ex', '492x492ex')]:
                try:
                    rq = urllib.request.Request(cand, headers={"User-Agent": UA, "Referer": "https://azteccu.github.io/jaehu-shop/"})
                    rr = urllib.request.urlopen(rq, timeout=25)
                    imgs = f"{rr.status} {rr.headers.get('Content-Type')} {len(rr.read())}B"
                    break
                except Exception as ex:
                    imgs = f"ERR {type(ex).__name__}"
        print(f"{num}\t{code}\ttag={ok_tag}\tsub={ok_sub}\tpid={ok_pid}\timg={imgs}\t{name[:40]}")
        if not (ok_tag and ok_sub and ok_pid):
            print("   LOC:", loc[:220])
    except Exception as e:
        print(f"{num}\tFAIL {type(e).__name__} {e}")
    time.sleep(0.4)
