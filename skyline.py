"""Turn the last 52 weeks of a public GitHub contribution calendar into an SVG.

Feed the JSON from the query in .github/workflows/skyline.yml to stdin.
The bridge and city are illustrations. Each column of light in the water is
one nonzero week, from oldest to newest. Its length is relative to the peak.
"""
from datetime import date, timedelta
import json
import random
import sys
from xml.etree import ElementTree


def read_weeks(payload):
    if payload.get('errors'):
        raise ValueError('GitHub could not return a complete contribution calendar')
    calendar = payload['data']['user']['contributionsCollection']['contributionCalendar']
    weeks = calendar['weeks'][-52:]
    if len(weeks) != 52:
        raise ValueError('Expected 52 weeks')
    counts = []
    last = None
    for i, week in enumerate(weeks):
        days = week['contributionDays']
        if not 1 <= len(days) <= 7 or (i < 51 and len(days) != 7):
            raise ValueError('Incomplete week')
        count = 0
        for day in days:
            stamp = date.fromisoformat(day['date'])
            if last and stamp != last + timedelta(days=1):
                raise ValueError('Noncontinuous calendar')
            number = day['contributionCount']
            if type(number) is not int or number < 0:
                raise ValueError('Unexpected contribution count')
            count += number
            last = stamp
        counts.append(count)
    return counts, last


def render(counts, end):
    rng = random.Random(415)
    out = []
    add = out.append
    peak, total = max(counts), sum(counts)
    date_label = end.strftime('%b %d, %Y')
    add(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 348" width="1120" height="348" role="img" aria-labelledby="title desc">
<title id="title">San Francisco Bay · {total:,} public contributions in 52 weeks through {date_label}</title>
<desc id="desc">Reflections show weekly contributions from oldest to newest. The peak was {peak}. Counts: {', '.join(map(str,counts))}.</desc>
<style>
  text {{ font-family:system-ui,Arial,sans-serif; fill:#fff }}
  .date {{ font:500 18px ui-monospace,monospace;fill:#e2ecff }}
  @media (prefers-reduced-motion:no-preference) {{
    .star {{ animation: sparkle 3.3s ease-in-out infinite alternate }}
    .lit {{ animation: glow 2.4s ease-in-out infinite alternate }}
    .traffic {{ animation: move 12s linear infinite }}
    .ferry {{ animation: sail 43s linear infinite }}
    .plane {{ animation: fly 38s linear infinite }}
  }}
  @keyframes sparkle {{ from {{opacity:.23}} to {{opacity:.96}} }}
  @keyframes glow {{ from {{opacity:.67}} to {{opacity:1}} }}
  @keyframes move {{ to {{stroke-dashoffset:-172}} }}
  @keyframes sail {{ from {{transform:translateX(-634px)}} to {{transform:translateX(566px)}} }}
  @keyframes fly {{ from {{transform:translate(-655px,40px)}} to {{transform:translate(615px,-44px)}} }}
</style>
<defs>
  <clipPath id="frame"><rect width="1120" height="348" rx="19"/></clipPath>
  <linearGradient id="dusk" x2="0" y2="1">
    <stop stop-color="#0a1735"/><stop offset=".29" stop-color="#243973"/>
    <stop offset=".65" stop-color="#8c629b"/><stop offset=".85" stop-color="#f29083"/><stop offset="1" stop-color="#ffc486"/>
  </linearGradient>
  <linearGradient id="ocean" x2="0" y2="1"><stop stop-color="#193e63"/><stop offset=".45" stop-color="#0b2546"/><stop offset="1" stop-color="#07182e"/></linearGradient>
  <linearGradient id="sun" x2="0" y2="1"><stop stop-color="#fff6c9"/><stop offset="1" stop-color="#ffa960"/></linearGradient>
  <linearGradient id="haze"><stop stop-color="#ffc5b0" stop-opacity="0"/><stop offset=".53" stop-color="#ffcfaf" stop-opacity=".68"/><stop offset="1" stop-color="#ffc5b0" stop-opacity="0"/></linearGradient>
  <pattern id="windows" width="7" height="10" patternUnits="userSpaceOnUse">
    <path d="M2 1v3m3 2v2" stroke="#96e0ff" stroke-width="1.5"/>
  </pattern>
  <g id="pier">
    <path d="M-15 220V81h6v139M9 220V81h6v139" fill="#7f2945"/>
    <path d="M-13 220V81h4v139M11 220V81h4v139" fill="#f46c49"/>
    <path d="M-10 93H11m-21 20h21m-21 23h21m-21 24h21m-21 28h21m-21 20h21" stroke="#97334a" stroke-width="6"/>
    <path d="M-10 91H11m-21 20h21m-21 23h21m-21 24h21m-21 28h21m-21 20h21" stroke="#ff9867" stroke-width="2"/>
    <path d="M-18 222v-8h36v8" fill="#1c294a"/>
    <path d="M-12 81v-5M12 81v-5" stroke="#5f2141" stroke-width="2"/>
    <g class="star" fill="#ffc58b"><circle r="2.5" cx="-12" cy="76"/><circle r="2.5" cx="12" cy="76"/></g>
  </g>
</defs>
<g clip-path="url(#frame)">
<rect width="1120" height="228" fill="url(#dusk)"/>
<circle cx="762" cy="202" r="87" fill="#ffbd95" opacity=".11"/>
<circle cx="762" cy="202" r="73" fill="url(#sun)"/>''')
    for _ in range(70):
        x, y = rng.randint(6, 1114), rng.randint(8, 137)
        if x < 516 and y < 93:
            continue
        add(f'<circle class="star" style="animation-delay:-{rng.randrange(7)}s" cx="{x}" cy="{y}" r="{rng.choice([.7,1,1.6])}" fill="#eff6ff" opacity=".7"/>')
    for x,y,w in [(490,116,300),(756,145,320),(411,154,367),(570,180,238),(70,135,244)]:
        add(f'<rect x="{x}" y="{y}" width="{w}" height="5" fill="url(#haze)"/>')
    add('''<g class="plane"><path d="M535 52l90-6" stroke="#a5e1ff" opacity=".47"/><path d="M625 46l-8-2 4 2-4 4z" fill="#fff"/></g>
<path fill="#765483" d="M0 210q120-32 240-13t191 7l106-27 71 18 50-6 99 20 95-24 71 10 89-29 108 20v42H0Z"/>
<path fill="#343966" d="M0 213l151-30 221 20 121-5 134 16 164-5 77-13 95 10 157-27v52H0Z"/>''')
    # Suspension cables and vertical hangers.
    for start, stop, vertex, depth in [(389,599,389,94),(599,925,762,83),(925,1135,1135,94)]:
        def cable(x):
            span = max(stop-vertex, vertex-start)
            return round(84 + depth*(1-((x-vertex)/span)**2),1)
        points = ' '.join(f'{x},{cable(x)}' for x in range(start,stop+1,2))
        add(f'<polyline points="{points}" fill="none" stroke="#b33645" stroke-width="3"/>')
        bars = ''.join(f'M{x} {cable(x)}V184' for x in range(start+8,stop,11))
        add(f'<path d="{bars}" stroke="#872842" opacity=".8"/>')
    add('''<use href="#pier" x="599"/><use href="#pier" x="925"/>
<path d="M375 187H1120" stroke="#532540" stroke-width="10"/>
<path d="M375 183H1120" stroke="#fc7952" stroke-width="3"/>
<path class="traffic" d="M375 182H1120" stroke="#fff7b5" stroke-dasharray="5 22 4 46 3 92" stroke-width="2.8"/>
<path d="M930 228q32-14 75-14l115-21v36" fill="#101e3e"/>''')
    for layer in range(2):
        x = -4
        while x < 482:
            width = rng.randint(9,27)
            h = rng.randint(30,81) if not layer else rng.randint(14,52)
            h = int(h * (1 if x < 365 else max(.18,(500-x)/135)))
            y = 225-h
            fill = '#31395c' if not layer else '#112541'
            add(f'<rect x="{x}" y="{y}" width="{width}" height="{h}" fill="{fill}"/>')
            if rng.random() < .68:
                add(f'<rect x="{x+2}" y="{y+2}" width="{width-5}" height="{h-3}" fill="url(#windows)" opacity=".5"/>')
            x += width + rng.randint(0,3)
        if not layer:
            add('''<path d="M97 220l21-128 20 128z" fill="#182749"/>
<path d="M119 111v106h14z" fill="#44517a"/>
<path d="M245 218v-76q0-39 18-39t18 39v76" fill="#152748"/>
<path d="M252 199v-68q0-22 11-22t11 22v68" fill="url(#windows)"/>
<path d="M302 222v-82h24v82" fill="#1c2e55"/>
<path d="M314 140v-17" stroke="#263154" stroke-width="3"/>''')
    add(f'''<path d="M0 223H1120" stroke="#0b1731" stroke-width="7"/>
<rect y="226" width="1120" height="123" fill="url(#ocean)"/>
<g class="ferry"><path d="M555 222h47l-9 7h-29z" fill="#08182e"/><path d="M566 222v-6h19l5 6z" fill="#d6ecff"/><path d="M571 219h11" stroke="#ffbc65" stroke-width="3"/></g>
<text x="34" y="51" style="font-size:38px;font-weight:700;letter-spacing:-1px">{total:,} public contributions</text>
<text x="36" y="81" style="font-size:21px;fill:#dbeaff">52 weeks through {date_label}</text>''')
    for _ in range(115):
        x,y = rng.randrange(1120),rng.randrange(233,309)
        add(f'<path d="M{x} {y}h{rng.randint(6,27)}" stroke="#6da7e6" opacity=".18"/>')
    # A fixed waterline makes different weeks comparable, including zero weeks.
    for i, count in enumerate(counts):
        x = 50 + i*20
        add(f'<rect x="{x-7}" y="232" width="14" height="3" rx="1.5" fill="#5e82a1"/>')
        if not count:
            continue
        length = 1 + round(12*count/peak)
        color = '#ffd688' if count == peak else '#69efde'
        add(f'<g class="lit" style="animation-delay:-{i%5*.5}s" stroke="{color}" stroke-width="3.5" stroke-linecap="round"><title>Week {i+1}: {count}</title>')
        for row in range(length):
            k = rng.randrange(3,7)
            add(f'<path d="M{x-k} {233.5+6*row}h{k*2}" opacity="{1-.035*row:.2f}"/>')
        add('</g>')
    start = end-timedelta(days=(end.weekday()+1)%7+51*7)
    for i in (0,13,26,39,51):
        d = start + timedelta(weeks=i)
        add(f'<text class="date" text-anchor="middle" x="{50+i*20}" y="334">{d.strftime("%b %d")}</text>')
    add('</g></svg>')
    result = '\n'.join(out)
    ElementTree.fromstring(result)
    return result


if __name__ == '__main__':
    print(render(*read_weeks(json.load(sys.stdin))))
