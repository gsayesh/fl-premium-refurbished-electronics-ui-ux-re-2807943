"""Mobile presentation boards: real 390x797 viewport renders inside phone frames."""
import json
LOGO_SYM = '<svg style="display:none"><symbol id="logo-mark" viewBox="0 0 40 40"><rect width="40" height="40" rx="12" fill="#0B3B2E"/><path d="M26.6 9.6A12 12 0 1 1 9.2 14.4" fill="none" stroke="#9BE8C9" stroke-width="3" stroke-linecap="round"/><path d="M8.2 9.2l.9 5.6 5.4-1.6" fill="none" stroke="#9BE8C9" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.6 26.4c0-6.6 4.2-11 11.2-11.2.1 7-4.4 11.3-11.2 11.2z" fill="#2FBF83"/><path d="M14.6 26.4l6.6-6.6" stroke="#0B3B2E" stroke-width="1.6" stroke-linecap="round"/></symbol></svg>'
SB = ('<div class="sb"><span>9:41</span><svg width="70" height="13" viewBox="0 0 70 13"><g fill="#0E1A16"><rect x="0" y="8" width="3.2" height="5" rx="1"/><rect x="5" y="5.5" width="3.2" height="7.5" rx="1"/>'
      '<rect x="10" y="3" width="3.2" height="10" rx="1"/><rect x="15" y="0.5" width="3.2" height="12.5" rx="1"/>'
      '<path d="M31 3.2a9 9 0 0 1 12 0l-1.6 1.7a6.6 6.6 0 0 0-8.8 0zM33.5 6.1a5.4 5.4 0 0 1 7 0l-1.7 1.7a3 3 0 0 0-3.6 0zM37 11.4l-1.9-1.9a2.6 2.6 0 0 1 3.8 0z"/>'
      '<rect x="46.5" y="1" width="21" height="11" rx="3.3" fill="none" stroke="#0E1A16" stroke-opacity=".45"/><rect x="48.4" y="2.9" width="15" height="7.2" rx="1.8"/><rect x="68.6" y="4.4" width="1.4" height="4" rx=".7" fill-opacity=".45"/></g></svg></div>')
def phone(shot, dark=False):
    sb = SB.replace('#0E1A16', '#ffffff') if dark else SB
    bg = '#082A20' if dark else '#fff'
    return (f'<div class="phone"><div class="scr" style="background:{bg}"><div class="isl"></div>{sb}'
            f'<img class="shot" src="../shots/{shot}" alt=""><div class="home"></div></div></div>')
B = [
 ('12-mobile-home', 'Mobile 390 · Homepage', 'Homepage on mobile', 12,
  'Thumb-zone tab bar with a raised Sell action · one-hand CTAs · swipeable configurable deal cards · the renewal story kept intact.',
  [('m-home-1.png', 'Hero + Device Passport', False), ('m-home-2.png', 'Category bento · 7 categories', False),
   ('m-home-3.png', 'Configurable deal cards', False), ('m-home-4.png', 'Impact & renewal loop', True)]),
 ('13-mobile-shop', 'Mobile 390 · Listing & product', 'Listing & product on mobile', 13,
  'Sticky filter / sort bar · bottom-sheet filters with live result count · swipe gallery · configurator with a sticky price + Buy now bar.',
  [('m-plp-1.png', 'Listing · 2-column grid', False), ('m-plp-2.png', 'Bottom-sheet filters', False),
   ('m-pdp-1.png', 'Product · gallery & price', False), ('m-pdp-2.png', 'Configurator + sticky buy bar', False)]),
]
jobs = []
for name, crumb, title, num, line, phones in B:
    cells = ''.join(f'<div class="cellp"><div style="zoom:.8">{phone(s, d)}</div><div class="cap"><b>{k+1}</b>{c}</div></div>' for k, (s, c, d) in enumerate(phones))
    html = f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="board.css"><style>body.board{{height:1060px;background:linear-gradient(180deg,#E9F0EB,#DDE9E1)}}
.lead2{{display:flex;justify-content:space-between;align-items:flex-end;padding:4px 64px 30px}}
.lead2 h1{{font-size:38px;letter-spacing:-.035em;font-weight:700;line-height:1.1}}
.lead2 p{{max-width:640px;font-size:15px;color:#54625B;line-height:1.55;text-align:right}}
.row{{display:flex;justify-content:space-between;padding:0 64px}}
.cellp{{display:flex;flex-direction:column;align-items:center}}</style></head>
<body class="board">{LOGO_SYM}
<div class="bh"><div class="t"><svg viewBox="0 0 40 40"><use href="#logo-mark"/></svg>Buyback Device<i></i><span>{crumb}</span></div><div class="r"><b>{title}</b>real 390 × 844 renders<em>{num} / 16</em></div></div>
<div class="lead2"><h1>{title}</h1><p>{line}</p></div>
<div class="row">{cells}</div></body></html>'''
    open(f'boards/{name}.html', 'w').write(html)
    jobs.append({"html": f"boards/{name}.html", "out": f"pages/{name}.png", "w": 1600, "h": 1060, "dpr": 1.5})
json.dump(jobs, open('tools/jobs_mobile_boards.json', 'w'))
