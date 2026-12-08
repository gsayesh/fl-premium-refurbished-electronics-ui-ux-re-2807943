"""Writes the page-slice presentation boards (desktop pages at 1:1) + render jobs."""
import json
LOGO = '<svg viewBox="0 0 40 40"><use href="#logo-mark"/></svg>'
S = [  # page, shot, url, title, part, total, top, bottom, number
 ('home', 'home-d.png', 'buybackdevice.com', 'Homepage', 1, 4, 0, 2003, 3),
 ('home', 'home-d.png', '', 'Homepage', 2, 4, 2003, 4138, 4),
 ('home', 'home-d.png', '', 'Homepage', 3, 4, 4138, 5937, 5),
 ('home', 'home-d.png', '', 'Homepage', 4, 4, 5937, 8243, 6),
 ('plp', 'plp-d.png', 'buybackdevice.com/laptops', 'Product listing', 1, 2, 0, 1712, 7),
 ('plp', 'plp-d.png', '', 'Product listing', 2, 2, 1712, 3837, 8),
 ('pdp', 'pdp-d.png', 'buybackdevice.com/laptops/macbook-pro-14-2021-m1-pro', 'Configurable product page', 1, 3, 0, 2352, 9),
 ('pdp', 'pdp-d.png', '', 'Configurable product page', 2, 3, 2352, 4300, 10),
 ('pdp', 'pdp-d.png', '', 'Configurable product page', 3, 3, 4300, 6595, 11),
]
jobs = []
for page, shot, url, title, part, tot, top, bot, num in S:
    h = bot - top
    chrome = 44 if url else 0
    H = 64 + chrome + h + 28
    radius = '14px 14px 0 0' if bot >= 8243 or (page == 'plp' and part == 2) else '14px'
    html = f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="board.css"><style>body.board{{height:{H}px}} .bh{{height:64px}} .frame{{border-radius:{'14px 14px 0 0' if url else '0'};}}</style></head>
<body class="board"><svg style="display:none"><symbol id="logo-mark" viewBox="0 0 40 40"><rect width="40" height="40" rx="12" fill="#0B3B2E"/><path d="M26.6 9.6A12 12 0 1 1 9.2 14.4" fill="none" stroke="#9BE8C9" stroke-width="3" stroke-linecap="round"/><path d="M8.2 9.2l.9 5.6 5.4-1.6" fill="none" stroke="#9BE8C9" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.6 26.4c0-6.6 4.2-11 11.2-11.2.1 7-4.4 11.3-11.2 11.2z" fill="#2FBF83"/><path d="M14.6 26.4l6.6-6.6" stroke="#0B3B2E" stroke-width="1.6" stroke-linecap="round"/></symbol></svg>
<div class="bh"><div class="t">{LOGO}Buyback Device<i></i><span>Website redesign · desktop 1440</span></div><div class="r"><b>{title}</b>part {part} of {tot}<em>{num} / 16</em></div></div>
<div class="frame" style="border-radius:{'14px 14px' if url else '0 0'} {'0 0' if part < tot else '14px 14px'}">
{f'<div class="chrome"><i></i><i></i><i></i><span class="url">🔒&nbsp; {url}</span></div>' if url else ''}
<div class="slice" style="height:{h}px"><img src="../shots/{shot}" style="margin-top:-{top}px" alt=""></div></div>
</body></html>'''
    name = f'{num:02d}-{page}-{part}'
    open(f'boards/{name}.html', 'w').write(html)
    dpr = min(1.0, 2400 / H)
    jobs.append({"html": f"boards/{name}.html", "out": f"pages/{name}.png", "w": 1600, "h": H, "dpr": round(dpr, 3)})
json.dump(jobs, open('tools/jobs_slices.json', 'w'), indent=0)
print(len(jobs), [j['h'] for j in jobs])
