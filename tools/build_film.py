#!/usr/bin/env python3
"""lines.json + cleaned narration durations + the shot list below → film.json (scenes, voice starts, subtitles, credits) and audio/cues.json.
Episode 7 follows its plan: black with an idling engine that cuts out; the cold open; the Mill Town title starting ON "This is Mill Town.";
then the drive — every stop opens on the route card (the car drives the red line to the next pin, a road-sign plate names the stop)
carrying the stop's first line. Quote cards hold in silence. Geometry (route, plant outlines) is in research/geo.json.
Shot values: a dict (one scene for the line), or {'cont': True, ...} to keep the previous scene and add items / set values.
'at' values: seconds after the line starts, or a negative fraction of the line."""
import json, os, copy
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.environ.get('DURFILE') or os.path.join(D, 'audio/vo/dur.json')))
GEO = json.load(open(os.path.join(D, 'research/geo.json'), encoding='utf-8'))
PAPERS = json.load(open(os.path.join(D, 'research/papers.json'), encoding='utf-8'))
GAP, QGAP, TITLE, END = 0.55, 1.4, 8.0, 18.0
IDLE, HUSH = 3.6, 0.9          # the engine idles on black, cuts out, a beat of silence, then the first picture
PRE_ROUTE, ROUTE_LEAD = 0.7, 1.3  # quiet before each route card; the stop line starts this long into the card (the car is already moving)
QUIET = {'h03', 'a08', 'b10', 'c09', 'd09', 'e08', 'f09', 'f11', 'g09', 'k08', 'i02', 'i07', 'i11', 'i15'}
STOP = {'hook': 0, 's1': 1, 's2': 2, 's3': 3, 's4': 4, 's5': 5, 's6': 6, 's7': 7, 's8': 8, 's9': 9}
DRIVE = {1: 2.6, 2: 0.0, 3: 0.0, 4: 1.6, 5: 4.4, 6: 4.0, 7: 1.8, 8: 4.0, 9: 2.0}

def I(k, **o): return dict(k=k, **o)
def hero(img, tag, **k): return dict(type='hero', img=img, tag=tag, **k)
def pair(L_, R_, **k): return dict(type='pair', L=L_, R=R_, **k)
def typ(lines, **k): return dict(type='type', lines=lines, **k)
def cont(**k): return dict(cont=True, **k)
def tn(a, b, **k): return dict(type='thennow', a=a, b=b, **k)
def A(view, year, **k): return dict(img=f'aer_{view}_{year}', year=year, grade='b' if year < 2004 else 'm', tag=AERTAG[year], **k)
def poly(name): return GEO['polys'][name]
def page(img, tag, **k): return dict(type='page', img=img, tag=tag, **k)
def paper(key, hl, **k):
    p = PAPERS[key]; return dict(type='paper', paper=key, date=k.pop('date'), hl=hl, **k)
def wall(photos, tag, **k): return dict(type='wall', photos=photos, tag=tag, **k)
def ST(text, at=.3, x=1540, y=200, s=64, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=100, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
AERTAG = {1937: 'KENOSHA FROM THE AIR · 12 AUG 1937 · USDA (PUBLIC DOMAIN)', 1956: 'KENOSHA FROM THE AIR · AUG 1956 · USDA (PUBLIC DOMAIN)',
          1963: 'KENOSHA FROM THE AIR · 24 JUNE 1963 · USDA (PUBLIC DOMAIN)', 1981: 'KENOSHA FROM THE AIR · 7 NOV 1981 · USGS (PUBLIC DOMAIN)',
          1986: 'KENOSHA FROM THE AIR · 5 SEPT 1986 · USGS NHAP (PUBLIC DOMAIN)', 1999: 'KENOSHA FROM THE AIR · 25 APRIL 1999 · USGS NAPP (PUBLIC DOMAIN)',
          2000: 'KENOSHA FROM THE AIR · 14 APRIL 2000 · USGS (PUBLIC DOMAIN)'}
for y in (2005, 2008, 2010, 2013, 2015, 2018, 2020, 2022, 2024): AERTAG[y] = f'KENOSHA FROM THE AIR · {y} · USDA NAIP (PUBLIC DOMAIN)'
NARA = ' · 1917–18 · WAR DEPARTMENT (NATIONAL ARCHIVES, PUBLIC DOMAIN)'
TC = 'THE TELEGRAPH-COURIER, KENOSHA'
AFL = 'RALLY TO SAVE THE KENOSHA ENGINE PLANT · MAY 2009 · PHOTO: AFL-CIO (CC BY 2.0)'
BAR = lambda what, y='2026': f'{what} · {y} · PHOTO: MICHAEL BARERA (CC BY-SA 4.0)'
CZ = lambda what: f'{what} · PHOTO: CHRISTOPHER ZIEMNOWICZ (PUBLIC DOMAIN)'
MAIN86 = A('main', 1986); MAINW = lambda y, **k: A('mainw', y, **k)

S = {
 # ── cold open ──
 'h01': dict(type='line', stopAt=-.62, lastIndex=3, fadeIn=1.0, tag='', items=[ST('DEC 1988', at=-.55, x=1560, y=180)]),
 'h02': dict(type='jobs', img='aer_mainw_1986', poly=poly('plant_mainw'), n=5500, tag=AERTAG[1986], cam=[[0, 960, 540, 1.0, 0], [8, 960, 560, 1.12, 0]],
             items=[ST('1902–1988', at=.4, x=1500, y=170, s=56), CT(5500, 'JOBS', at=-.55, x=1520, y=900, s=110)]),
 'h03': typ(['A big company leaves.', 'A town dies.'], s=96, step=1.4, img='aer_mainw_1986', grade='b', dim=.8, at=-.45),
 'h04': dict(type='census', pts=[[1980, 77685], [1990, 80426], [2000, 90352], [2010, 99218], [2020, 99986]], at=-.42, draw=3.6, img='harbor26'),
 'h05': dict(type='route', all=1, drive=5.5, stop=9, img='aer_city_1986', l1='KENOSHA, WISCONSIN', l2='9 stops · then and now', signAt=-.2),
 'h06': pair(dict(img='rambler_hc', box=[90, 120, 860, 760], tag='1902–03 RAMBLER · KENOSHA HISTORY CENTER · PHOTO: MICHAEL BARERA (CC BY-SA 4.0)'),
             dict(img='amc_four', box=[980, 210, 850, 760], at=-.55, tag='AMC 2.5 L ENGINE, BUILT IN KENOSHA · PHOTO: MICHAEL BARERA (CC BY-SA 4.0)')),
 # h07 "This is Mill Town." plays over the title sequence (no picture under the line)
 # ── stop 1 ──
 'a02': dict(MAIN86, type='hero', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.1], fx=.3, fy=.3,
             items=[I('outline', poly=poly('plant_main'), at=-.45, label='KENOSHA MAIN PLANT'), ST('107 ACRES', at=-.55, x=1520, y=900, s=60)]),
 'a03': hero('omni', '1985 DODGE OMNI, PHOTOGRAPHED IN PENNSYLVANIA · PHOTO: CUTLASS (CC0)', era='s', cap='A DODGE OMNI · LIKE THE ONES BUILT IN KENOSHA',
             items=[I('txt', text='OMNI · HORIZON · DIPLOMAT · FIFTH AVENUE · FURY', x=960, y=900, s=30, f='Mono', w=600, al='center', at=-.45)]),
 'a04': typ(['No. 1', 'for quality'], s=130, step=.6, redLine=0, img='aer_main_1986', grade='b', sub='Chrysler’s own rating, December 1988'),
 'a05': typ(['The last day.'], s=120, img='aer_main_1986', grade='b', dim=.85, sub='Workers at the gate. A man dressed as the Grim Reaper, keeping vigil.'),
 'a06': typ(['21 December 1988?', '23 December 1988?'], s=86, step=1.6, img='aer_main_1986', grade='b', dim=.85,
            sub='The records disagree. Either way: the week before Christmas.'),
 'a07': tn(A('main', 1986), A('main', 2024), wipe=.2, wipeDur=3.4, lines=[dict(poly=poly('plant_main'), at=0, keep=1)], cam=[[0, 960, 540, 1.0, 0], [9, 960, 540, 1.06, 0]]),
 'a08': dict(type='lapse', frames=[dict(img='aer_main_1986', year=1986), dict(img='aer_main_1981', year=1981), dict(img='aer_main_1963', year=1963),
             dict(img='aer_main_1956', year=1956)], per=1.2, start=-.4, tag='THE SAME GROUND · USGS AND USDA AERIALS (PUBLIC DOMAIN)'),
 # ── stop 2 ──
 'b02': page('rambler1909_cover', 'RAMBLER CATALOGUE · THOMAS B. JEFFERY COMPANY, KENOSHA · c. 1909 (NYPL, PUBLIC DOMAIN)', bg='aer_main_1937',
             items=[I('portrait', img='tbjeffery', x=1480, y=520, w=300, at=-.6, name='THOMAS B. JEFFERY', life='1845–1910')]),
 'b03': hero('aer_mainw_1937', AERTAG[1937], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.12],
             items=[I('outline', poly=poly('jeffery_mainw'), at=-.5, label='THE WORKS AND THE TEST TRACK · 1937'), ST('1900', at=.3), ST('$65,000', at=-.45, x=1560, y=880, s=70)]),
 'b04': hero('rambler1901', 'CHARLES T. JEFFERY IN THE 1901 RAMBLER PROTOTYPE (PUBLIC DOMAIN)', era='a', fy=.45, items=[ST('1902', at=-.45)]),
 'b05': paper('p1902', [], date='19 JUNE 1902', zAt=.3, zDur=1.8),
 'q01': paper('p1902', ['RAMBLER WAS FIRST', 'The great sale of the Rambler automobile is proving a surprise to even the managers of the factory'], date='19 JUNE 1902',
              zAt=0, zDur=.01, hlAt=.4, hlPer=.6, card=dict(q=['“The great sale of the Rambler', 'automobile is proving a surprise', 'to even the managers of the factory.”'],
              who='The Telegraph-Courier', role='KENOSHA · 19 JUNE 1902'), cardAt=1.6),
 'b06': hero('rambler1909_44', 'RAMBLER MODEL 44 · CATALOGUE c. 1909 (NYPL, PUBLIC DOMAIN)', era='a', fy=.5,
             items=[CT(1500, 'CARS IN 1902', at=.2, x=1500, y=300, pre='≈ '), I('txt', text='OLDSMOBILE · 1901', x=330, y=880, s=34, f='Mono', w=600, at=-.45),
                    I('txt', text='RAMBLER · 1902', x=330, y=930, s=34, f='Mono', w=600, c='#E5512F', at=-.55), I('txt', text='FORD · 1903', x=330, y=980, s=34, f='Mono', w=600, at=-.75)]),
 'b07': page('jeffery_plant1909', 'RAMBLER CATALOGUE c. 1909 · “THE LARGEST AUTOMOBILE FACTORY IN THE WORLD” (NYPL, PUBLIC DOMAIN)', sc=1.0,
             cam=[[0, 960, 540, 1.0, 0], [3, 960, 360, 1.7, 0], [7, 980, 300, 2.1, 0]]),
 'b08': paper('p1910', ['JEFFERY IS OEM', 'died at the Grand Hotel at Pompeii'], date='7 APRIL 1910', zAt=.4, zDur=2.2, hlAt=2.4),
 'b09': paper('p1915', ['miraculous escape of Charles T. Jeffery'], date='13 MAY 1915', zAt=.4, zDur=2.4, hlAt=-.55),
 'b10': hero('jeffery_drawing', 'THE JEFFERY WORKS, KENOSHA · c. 1916 (PUBLIC DOMAIN)', era='a', z=[1.0, 1.15]),
 # ── stop 3 ──
 'c02': page('nash_share', 'NASH MOTORS COMPANY SHARE CERTIFICATE · 1919 (PUBLIC DOMAIN)', rot=1.5, bg='aer_mainw_1937',
             items=[I('portrait', img='cnash', x=1500, y=520, w=280, at=.3, name='CHARLES W. NASH', life='1864–1948')]),
 'c03': paper('p1916', ['The Sale of the Jeffery Plant', 'By far the biggest event in the recent history of Kenosha was the sale of the Jeffery plant'],
              date='20 JULY 1916', zAt=.3, zDur=2.4, hlAt=-.45, hlPer=.5),
 'q02': paper('p1916', ['The Jeffery plant was regarded as a fixture in Kenosha'], date='20 JULY 1916', zAt=0, zDur=1.2, hlAt=1.0, hlPer=.5,
              card=dict(q=['“The Jeffery plant', 'was regarded as a fixture', 'in Kenosha.”'], who='The Telegraph-Courier', role='KENOSHA · 20 JULY 1916'), cardAt=2.2),
 'c04': hero('nara_aisle', 'MAIN AISLE, NASH MOTORS PLANT, KENOSHA' + NARA, era='a', items=[ST('1917', at=-.4)]),
 'c05': wall([dict(img='nara_foundry', x=520, y=330, w=640, h=420, r=-2, at=-.35, cap='THE FOUNDRY'), dict(img='nara_lathe', x=1380, y=330, w=640, h=420, r=2, at=-.48, cap='THE LATHE ROOM'),
              dict(img='nara_die', x=520, y=780, w=640, h=420, r=1.5, at=-.62, cap='DIE-SINKERS'), dict(img='nara_gears', x=1380, y=780, w=640, h=420, r=-1.5, at=-.8, cap='TESTING GEARS')],
             'NASH MOTORS, KENOSHA' + NARA, nofence=1),
 'c06': hero('nara_carloads', '44 CARLOADS OF NASH QUADS IN THE RAILROAD YARDS, KENOSHA' + NARA, era='a', z=[1.0, 1.15], items=[CT(44, 'FREIGHT CARS · ONE PHOTOGRAPH', at=-.55)]),
 'c07': hero('nash1925', '1925 NASH (PUBLIC DOMAIN)', era='s', items=[ST('1937 · KELVINATOR', at=-.3, x=520, y=200, s=50), ST('MAY 1954 · AMERICAN MOTORS', at=-.75, x=620, y=330, s=50)]),
 'c08': typ(['1902 → 1954'], s=130, redLine=0, sub='52 years of Kenosha cars before American Motors existed', img='aer_mainw_1937', grade='b'),
 'c09': hero('aer_mainw_1956', AERTAG[1956], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.1]),
 # ── stop 4 ──
 'd02': hero('aer_main_1956', AERTAG[1956], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.12], fx=.6, fy=.5,
             items=[I('outline', poly=poly('plant_main'), at=-.5, label='THE PLANT'), I('cap', text='STREETS OF HOUSES · CLOSE ENOUGH TO WALK', x=60, y=980, at=-.75)]),
 'd03': hero('greetings1945', 'GREETINGS FROM KENOSHA · 1945 POSTCARD (CURT TEICH) · SCAN: STEVE SHOOK (CC BY 2.0)', era='s'),
 'd04': hero('andys', CZ('AMC AND RAMBLER CLUBS, ANDY’S DRIVE-IN, KENOSHA'), era='s', items=[ST('1950', at=.3), I('txt', text='SMALLER CARS', x=960, y=880, s=60, w=700, al='center', at=-.65)]),
 'd05': typ(['1958: the only make', 'that sold more', '1961: No. 3 in America'], s=74, step=1.3, redLine=2, img='metro_lake', grade='s', dim=.82),
 'd06': hero('aer_main_1963', AERTAG[1963], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.08], items=[CT(14300, 'UAW LOCAL 72 MEMBERS · NOV 1960', at=.3)]),
 'd07': hero('brass_mill', 'AMERICAN BRASS, KENOSHA WORKS · HAER (LIBRARY OF CONGRESS, PUBLIC DOMAIN)', era='b',
             items=[I('txt', text='BRASS · MATTRESSES · UNDERWEAR · CARS', x=960, y=880, s=40, f='Mono', w=600, al='center', at=-.55)]),
 'd08': tn(A('main', 1956), A('main', 2024), wipe=.2, wipeDur=3.4, lines=[dict(poly=poly('plant_main'), at=0, keep=1)]),
 'd09': hero('aer_lake_1956', AERTAG[1956], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.15, 1.0]),
 # ── stop 5 ──
 'e02': paper('p1916a', ['the world’s biggest metal bed factory'], date='13 JULY 1916', zAt=.3, zDur=2.2, hlAt=-.5),
 'e03': hero('aer_lake_1956', AERTAG[1956], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.1],
             items=[I('outline', poly=poly('plant_lake'), at=-.5, label='SIMMONS → AMERICAN MOTORS'), ST('1960', at=-.35)]),
 'e04': hero('aer_lake_1963', AERTAG[1963], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.05],
             items=[I('outline', poly=poly('plant_lake'), at=.2, label='THE LAKEFRONT PLANT'), I('hold', at=-.5)]),
 'e05': wall([dict(img='hornets_lake', x=500, y=320, w=660, h=400, r=-2, at=-.3), dict(img='javelin_kenosha', x=1400, y=320, w=600, h=400, r=1.5, at=-.45),
              dict(img='metro_lake', x=500, y=770, w=620, h=400, r=1.5, at=-.6), dict(img='andys', x=1400, y=770, w=660, h=400, r=-1.5, at=-.75)],
             'AMERICAN MOTORS CARS IN KENOSHA · PHOTOS: CHRISTOPHER ZIEMNOWICZ (PUBLIC DOMAIN)', nofence=1),
 'e06': hero('alliance', CZ('1984 AMC-RENAULT ALLIANCE'), era='s', items=[ST('APR 1982', at=-.35)]),
 'e07': hero('aer_lake_1981', AERTAG[1981], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.08], items=[CT(6500, 'ON LAYOFF · JULY 1984', at=-.55, pre='≈ ')]),
 'e08': typ(['Who would buy', 'a company like this?'], s=90, step=.9, img='aer_lake_1986', grade='b', at=-.45),
 # ── stop 6 ──
 'f02': typ(['1987'], s=150, redLine=0, sub='Chrysler buys American Motors. What it wants is Jeep.', img='aer_main_1986', grade='b'),
 'f03': hero('aer_main_1986', AERTAG[1986], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.05, 1.15],
             items=[ST('THE UNION', at=-.35, x=500, y=880, s=48, rot=-3), ST('THE CITY', at=-.48, x=960, y=880, s=48, rot=2), ST('THE STATE', at=-.6, x=1420, y=880, s=48, rot=-2)]),
 'q03': paper('crec', ['letter'], date='25 FEBRUARY 1988', src='CONGRESSIONAL RECORD · EXTENSIONS OF REMARKS · 25 FEBRUARY 1988, P. 2535 (PUBLIC DOMAIN)', zAt=0, zDur=1.4, hlAt=1.0, hlPer=.45,
              card=dict(q=['“The company committed itself', 'to maintaining auto production', 'for 3 to 5 years.”'], who='Roger Bybee', role='TESTIMONY · ON CHRYSLER’S LETTER OF 26 JUNE 1987'), cardAt=2.2),
 'f04': typ(['27 January 1988'], s=120, redLine=0, sub='Chrysler: car assembly in Kenosha will end this year', img='aer_main_1986', grade='b'),
 'f05': typ(['“Market demand.”', '“Production inefficiencies.”'], s=80, step=1.6, sub='Chrysler’s stated reasons — and “could”, not “would”', img='aer_main_1986', grade='b', dim=.85),
 'f06': hero('aer_main_1986', AERTAG[1986], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.1, 1.2], fx=.35, fy=.3,
             items=[ST('28 JAN 1988', at=-.6), I('cap', text='A TAVERN ACROSS FROM THE MAIN PLANT ANSWERED ON ITS SIGN', x=60, y=980, at=-.7)]),
 'f07': page('crec', 'CONGRESSIONAL RECORD · EXTENSIONS OF REMARKS · 25 FEBRUARY 1988 (PUBLIC DOMAIN)', rot=-1.0, bg='aer_main_1986'),
 'q04': paper('crec', ['steagall'], date='25 FEBRUARY 1988', src='CONGRESSIONAL RECORD · EXTENSIONS OF REMARKS · 25 FEBRUARY 1988, P. 2535 (PUBLIC DOMAIN)', zAt=0, zDur=1.4, hlAt=1.0, hlPer=.45,
              card=dict(q=['“Kenoshans, after 89 years of service,', 'are being told they will no longer', 'be employed by Chrysler.”'], who='Ed Steagall', role='PRESIDENT, UAW LOCAL 72 · TESTIMONY TO CONGRESS', fs=44), cardAt=2.2),
 'f08': hero('aer_main_1986', AERTAG[1986], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.06],
             items=[CT(200, 'MILLION DOLLARS AND MORE · THE 1988 AGREEMENT', at=-.45, pre='$', x=960, y=540, s=150, al='center')]),
 'f09': typ(['It did not keep the cars.'], s=96, img='aer_main_1986', grade='b', dim=.85),
 'f10': dict(type='jobs', img='aer_mainw_1986', poly=poly('plant_mainw'), n=5500, dark=.25, tag=AERTAG[1986],
             items=[CT(5500, 'JOBS · DECEMBER 1988', at=-.5, x=1520, y=900, s=110), I('txt', text='“a fixture in Kenosha” — 1916', x=80, y=160, s=40, it=1, at=.2)]),
 'f11': hero('aer_main_1999', AERTAG[1999], era='b', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.08]),
 # ── stop 7 ──
 'g02': hero('engine_line1997', 'KENOSHA ENGINE ASSEMBLY LINE · 1997 · PHOTO: JIM TROTTIER (CC BY-SA 2.0)', era='s', z=[1.05, 1.15]),
 'g03': hero('amc_four', BAR('AMC 2.5 L ENGINE BUILT IN KENOSHA · KENOSHA HISTORY CENTER'), era='m', items=[CT(1000, 'ENGINE WORKERS, 1989–2010', at=.3, pre='≈ '), ST('22 YEARS', at=-.6, x=1560, y=200)]),
 'g04': hero('aer_main_2005', AERTAG[2005], era='m', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.08],
             items=[I('outline', poly=poly('engine_main'), at=.3, label='KENOSHA ENGINE'), ST('$450 MILLION', at=-.45, x=1500, y=880, s=64)]),
 'g05': hero('rally09_plant', AFL, era='s', items=[ST('1 MAY 2009', at=-.45)]),
 'g06': wall([dict(img='rally09_quality', x=330, y=420, w=420, h=560, r=-2, at=-.2), dict(img='rally09_needs', x=820, y=380, w=560, h=420, r=1.5, at=-.35),
              dict(img='rally09_kid', x=1330, y=420, w=560, h=420, r=-1, at=-.5), dict(img='rally09_invest', x=1680, y=760, w=420, h=320, r=2, at=-.65),
              dict(img='rally09_fence', x=1100, y=790, w=520, h=360, r=-1.5, at=-.78)], AFL, cam=[[0, 960, 540, 1.0, 0], [8, 960, 540, 1.04, 0]]),
 'g07': hero('rally09_keep', AFL, era='s', items=[ST('22 OCT 2010', at=-.5, s=60), CT(575, 'JOBS', at=-.3, x=1500, y=880)]),
 'g08': dict(type='lapse', frames=[dict(img='aer_main_2005', year=2005), dict(img='aer_main_2010', year=2010), dict(img='aer_main_2013', year=2013, note='DEC 2012 – APR 2013: DEMOLISHED'),
             dict(img='aer_main_2015', year=2015), dict(img='aer_main_2024', year=2024)], per=1.6, start=.1, poly=poly('engine_main'), tag='USDA NAIP AERIALS (PUBLIC DOMAIN)'),
 'g09': hero('aer_mainw_2013', AERTAG[2013], era='m', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.08],
             items=[I('outline', poly=poly('site_mainw'), at=.2, label='107 ACRES')]),
 # ── stop 8 ──
 'k02': tn(A('lake', 1986), A('lake', 1999), wipe=-.25, wipeDur=2.4, lines=[dict(poly=poly('plant_lake'), at=0, keep=1)], items=[ST('1994 · $1', at=-.6, x=1560, y=880, s=64)]),
 'k03': tn(A('lake', 1963), A('lake', 2024), wipe=-.7, wipeDur=3.0, lines=[dict(poly=poly('plant_lake'), at=0, keep=1)], items=[ST('$18.5 MILLION', at=.3, x=1560, y=880, s=60)],
           cam=[[0, 960, 540, 1.0, 0], [10, 960, 540, 1.06, 0]]),
 'k04': hero('harbor26', BAR('HARBORPARK, KENOSHA'), era='m', items=[ST('69 ACRES', at=.3)]),
 'k05': pair(dict(img='museum22', box=[80, 140, 900, 700], tag=BAR('KENOSHA PUBLIC MUSEUM', '2022')),
             dict(img='mammoth', box=[1060, 90, 780, 880], at=-.55, fy=.3, tag='THE SCHAEFER MAMMOTH · PHOTO: SAMANTHA MACHALIK (CC BY-SA 4.0)')),
 'k06': hero('streetcar26', BAR('STREETCAR AT THE PROMENADE, HARBORPARK'), era='m', items=[ST('JUNE 2000', at=.2)]),
 'k07': hero('aer_mainw_2024', AERTAG[2024], era='m', box=[0, 0, 1920, 1080], noflash=1, z=[1.0, 1.1],
             items=[I('outline', poly=poly('site_mainw'), at=.1, label='THE OLD PLANT SITE · SEPT 2024'), ST('$23.5 MILLION', at=-.5, x=1500, y=900, s=56),
                    I('cap', text='THE INNOVATION CENTER OPENED HERE IN OCTOBER 2025', x=60, y=990, at=-.6)]),
 'k08': typ(['So did Kenosha', 'really come back?'], s=96, step=.9, img='harbor22', grade='m', dim=.8),
 # ── stop 9 ──
 'i02': typ(['What didn’t come back.'], s=100, img='downtown06', grade='m', dim=.82),
 'i03': typ(['60%', 'in jobs paying $28,000 a year or less', '1 in 5 · no job three years later'], s=80, step=1.6, redLine=0, img='uaw2010', grade='s', dim=.84,
            tag='RETRAINING PROGRAMME FOR EX-CHRYSLER WORKERS · AS REPORTED BY ISTHMUS (2008)'),
 'i04': typ(['Amazon · 3,000+', 'Uline · headquarters'], s=88, step=1.4, img='ave30_25', grade='m', dim=.82, tag='LARGEST PRIVATE EMPLOYERS · KENOSHA AREA BUSINESS ALLIANCE'),
 'i05': typ(['Some of it pays well.', 'A lot of it pays less', 'than the line did.'], s=80, step=1.2, img='townhouses25', grade='m', dim=.82),
 'i06': typ(['$3 billion · 750 jobs'], s=100, redLine=0, sub='A new drug plant in Kenosha County, announced December 2024', img='sixth15', grade='m'),
 'i07': typ(['Now the other number.'], s=96, img='harbor22', grade='m', dim=.84),
 'i08': dict(type='census', pts=[[1980, 77685], [1990, 80426], [2000, 90352], [2010, 99218], [2020, 99986]], at=.1, draw=5.0, img='harbor26'),
 'i09': dict(type='census', pts=[[1980, 123137], [2020, 169151]], at=.4, draw=3.0, vmin=110000, vmax=175000, title='PEOPLE IN KENOSHA COUNTY', img='lakefront20',
             items=[I('cap', text='THE CITY ADDED LAND ON ITS WESTERN EDGE', x=60, y=990, at=.2)]),
 'i10': hero('station16', 'KENOSHA METRA STATION · PHOTO: ADAM MOSS (CC BY-SA 2.0)', era='m',
             items=[I('txt', text='CHICAGO ← 65 MILES', x=120, y=880, s=40, f='Mono', w=600, at=.3), I('txt', text='40 MILES → MILWAUKEE', x=1800, y=880, s=40, f='Mono', w=600, al='right', at=.6)]),
 'i11': typ(['The town came back.', 'Not every family did.'], s=96, step=1.4, img='harbor26', grade='m', dim=.82),
 'i12': hero('home25b', 'KENOSHA HOMECOMING · JULY 2025 · PHOTO: CHRISTOPHER ZIEMNOWICZ (CC BY 4.0)', era='m'),
 'i13': wall([dict(img='home25a', x=520, y=330, w=660, h=440, r=-1.5, at=-.2), dict(img='hornets_lake', x=1380, y=330, w=660, h=400, r=1.5, at=-.4),
              dict(img='metro_lake', x=520, y=780, w=620, h=400, r=1, at=-.6), dict(img='home25c', x=1380, y=780, w=620, h=420, r=-1, at=-.8)],
             'KENOSHA HOMECOMING 2025 · RAMBLER CENTENNIAL 2002 · PHOTOS: CHRISTOPHER ZIEMNOWICZ (CC BY 4.0 / PUBLIC DOMAIN)', nofence=1),
 'i14': hero('hornets_lake', CZ('AMC HORNETS BY THE LAKE, KENOSHA'), era='m', z=[1.0, 1.12]),
 'i15': hero('home25a', 'KENOSHA HOMECOMING · JULY 2025 · PHOTO: CHRISTOPHER ZIEMNOWICZ (CC BY 4.0)', era='m', items=[ST('2028', at=.3, s=90)]),
 'i16': typ(['Next time on Mill Town', 'Zenith & RCA'], s=84, step=.9, redLine=1),
}
CARDS = {l['id']: l.get('card') for l in L}

# ── timeline ──
scenes, subs, voice, cues = [], [], [], []
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(vt - t0 + (v if v >= 0 else -v * d), 3)
add(dict(type='black', stopN=0), 0.0); cues.append(dict(k='idle', t=0.0, d=IDLE))
t = IDLE + HUSH; prev_ch = None; title_t = None
for l in L:
    lid, ch = l['id'], l['chapter']; stop = STOP[ch]
    if lid in CARDS and CARDS[lid]:   # a silent quote card (or newspaper card)
        c = CARDS[lid]; sh = copy.deepcopy(S.get(lid, {})); sc = dict(sh)
        if sc.get('type') == 'card' or not sc: sc.update(type='card', q=c['q'], who=c.get('who'), role=c.get('role'), src=c.get('src'))
        sc['stopN'] = stop; add(sc, t); t += c['hold'] + .9; prev_ch = ch; continue
    d = DUR[lid]
    if ch != prev_ch and ch.startswith('s'):   # a new stop: the route card carries the stop's first line
        t += PRE_ROUTE; dr = DRIVE[stop]
        sg = GEO['stops'][stop - 1]
        sc = add(dict(type='route', stop=stop, drive=dr, l1=sg['l1'], l2=sg['l2'], stopN=stop, line=lid), t); cues.append(dict(k='drive', t=round(t, 3), d=dr))
        vt = t + ROUTE_LEAD; voice.append(dict(id=lid, t=round(vt, 3), d=d)); subs.append(dict(t0=round(vt, 3), t1=round(vt + d, 3), text=' · '.join(l['subs'])))
        t = max(vt + d + .9, t + dr + 2.2); prev_ch = ch; continue
    prev_ch = ch; vt = t
    if lid == 'h07':   # "This is Mill Town." — the title sequence starts on the word "This"
        vt = round(vt * 30) / 30; title_t = vt; add(dict(type='title', stopN=0), vt)
        voice.append(dict(id=lid, t=round(vt, 3), d=d)); cues.append(dict(k='title', t=vt))
        t = vt + TITLE + .3; continue
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    if sh.get('cont'):
        last = scenes[-1]
        for it in sh.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
        for k, v in sh.get('set', {}).items(): last[k] = rel(v, vt, last['t0'], d)
    else:
        sc = copy.deepcopy(sh); sc['line'] = lid; sc['vd'] = d; sc['stopN'] = stop
        add(sc, max(0.0, vt - .25))
    voice.append(dict(id=lid, t=round(vt, 3), d=d))
    if any(l['subs']):
        tot = sum(len(s) for s in l['subs']); a = vt
        for s in l['subs']:
            b = a + d * len(s) / tot; subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=s)); a = b
    t = vt + d + (QGAP if lid in QUIET else GAP)
# aerial stills become camera moves so outlines stay on the ground they mark
for sc in scenes:
    if sc['type'] == 'hero' and str(sc.get('img', '')).startswith('aer_'):
        z0, z1 = sc.pop('z', [1.0, 1.06]); fx, fy = sc.pop('fx', .5), sc.pop('fy', .5); sc.pop('box', None); sc.pop('noflash', None)
        cx, cy = 960 + (fx - .5) * 1920 * (1 - 1 / max(z0, z1)), 540 + (fy - .5) * 1080 * (1 - 1 / max(z0, z1))
        sc.update(type='aer', cam=[[0, cx, cy, z0, 0], [sc.get('vd', 6) + 1.5, cx, cy, z1, 0]])
end = add(dict(type='end', img='home25b', stopN=None), t + .4); DURT = round(t + .4 + END, 3); cues.append(dict(k='restart', t=round(t + .4, 3)))
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
# the cold open's first picture fades up from black after the engine cuts out
scenes[1]['fadeIn'] = 1.0
CREDITS = ['What Happened to Kenosha After AMC? The Car Town That Came Back',
           'AERIAL PHOTOGRAPHS · USDA (1937, 1956, 1963) · USGS NHAP/NAPP (1981, 1986, 1999) · USDA NAIP (2005–2024) · VIA UW–MADISON ROBINSON MAP LIBRARY',
           'NEWSPAPER · THE TELEGRAPH-COURIER, KENOSHA (1902–1916) · LIBRARY OF CONGRESS, CHRONICLING AMERICA',
           'NASH MOTORS 1917–18 · WAR DEPARTMENT, NATIONAL ARCHIVES · RAMBLER CATALOGUES · NEW YORK PUBLIC LIBRARY',
           'TESTIMONY · CONGRESSIONAL RECORD, 25 FEBRUARY 1988 · AMERICAN BRASS · HAER, LIBRARY OF CONGRESS',
           'PHOTOGRAPHS · AFL-CIO · MICHAEL BARERA · CHRISTOPHER ZIEMNOWICZ · DAVID WILSON · JIM TROTTIER · ADAM MOSS',
           'ALPHABETA135 · RICHIE DIESTERHEFT · ARTISTMAC · ASHER HEIMERMANN · SAMANTHA MACHALIK · STEVE SHOOK · TOM BARRETT',
           '(CC BY / CC BY-SA / PUBLIC DOMAIN — FULL LIST IN THE DESCRIPTION)',
           'FIGURES · U.S. CENSUS (SEWRPC) · LOCAL 72 · ISTHMUS · BIZTIMES · WPR · KABA',
           'ENGINE SOUNDS · WIKIMEDIA COMMONS (CC BY 3.0 / PUBLIC DOMAIN) · MUSIC · ORIGINAL SCORE']
papers = {k: dict(w=v['w'], h=v['h'], boxes=v['boxes']) for k, v in PAPERS.items()}
film = dict(dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS, route=GEO['route'], papers=papers)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'pair', 'wall', 'page') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
    if s['type'] in ('card', 'paper'): cues.append(dict(k='paper', t=s['t0']))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], stop=s.get('stopN'), line=s.get('line')) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, title at {title_t}')
for s in scenes:
    if s['type'] == 'route': print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} Stop {s['stop']} · {s['l1']}")
