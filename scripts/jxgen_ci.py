#!/usr/bin/env python3
"""刷新江西广电(今视频)官方直播地址，写入 dianxin.txt / dianxin.m3u"""
import hashlib, time, json, random, pathlib, urllib.request

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36')
SALT = 'gXmNaQROStYfd'
ETAG_CHARS = 'ABCDEFGHJKMNPQRSTWXYZabcdefhijkmnprstwxyz2345678oOLl9gqVvUuI1'
UUID = hashlib.md5(f'jxntv:{UA}'.encode()).hexdigest()[:12]
CHANNELS = [
    ('江西卫视', 'tv_jxtv1.m3u8'),
    ('江西都市', 'tv_jxtv2.m3u8'),
    ('江西经济生活', 'tv_jxtv3_hd.m3u8'),
    ('江西公共农业', 'tv_jxtv5.m3u8'),
    ('江西少儿', 'tv_jxtv6.m3u8'),
    ('江西新闻', 'tv_jxtv7.m3u8'),
    ('江西移动电视', 'tv_jxtv8.m3u8'),
    ('江西陶瓷', 'tv_taoci.m3u8'),
]
ROOT = pathlib.Path(__file__).resolve().parent.parent

def token(stream):
    t = str(int(time.time()))
    etag = ''.join(random.choice(ETAG_CHARS) for _ in range(8))
    auth = hashlib.md5((t + stream + etag + SALT).encode()).hexdigest()
    body = json.dumps({'t': t, 'stream': stream, 'uuid': UUID}).encode()
    req = urllib.request.Request(
        'https://cdnauth.jxgdw.com/liveauth/pc', data=body, method='POST',
        headers={'User-Agent': UA, 'Accept': 'application/json',
                 'Content-Type': 'application/json',
                 'Origin': 'https://www.jxntv.cn', 'Referer': 'https://www.jxntv.cn/live/',
                 'Authorization': auth, 'ETag': etag, 'GPU': 'Apple, Apple M1'})
    j = json.loads(urllib.request.urlopen(req, timeout=15).read())
    return f"https://yun-live.jxtvcn.com.cn/live-jxtv/{stream}?source=pc&t={j['t']}&token={j['token']}&uuid={UUID}"

def main():
    rows = []
    for name, stream in CHANNELS:
        try:
            rows.append((name, token(stream)))
        except Exception as e:
            print('fail', name, e)
    print('江西台', len(rows))
    base = (ROOT / 'scripts/jx_base.txt').read_text(encoding='utf-8').rstrip('\n')
    txt = base + '\n[江西本地],#genre#\n' + '\n'.join(f'{n},{u}' for n, u in rows) + '\n'
    (ROOT / 'dianxin.txt').write_text(txt, encoding='utf-8')
    m3u = ['#EXTM3U x-tvg-url="https://fastly.jsdelivr.net/gh/X-Z-Y-xzy/tv@main/epg.xml"']
    group = None
    for line in txt.splitlines():
        if line.endswith('#genre#'):
            group = line.split(',')[0].strip('[]')
            continue
        if ',' in line:
            name, url = line.split(',', 1)
            m3u.append(f'#EXTINF:-1 tvg-name="{name}" group-title="{group}",{name}')
            m3u.append(url)
    (ROOT / 'dianxin.m3u').write_text('\n'.join(m3u) + '\n', encoding='utf-8')
    print('written dianxin.txt / dianxin.m3u')

if __name__ == '__main__':
    main()
