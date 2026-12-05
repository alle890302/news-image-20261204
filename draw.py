#!/usr/bin/env python3
"""Draw entry.png for make.fun news-image-20261204.

"THE WORLD IN ONE DAY — Friday 4 December 2026": 50 dated stories,
15 regions, 31 fields. Cream paper, dark navy masthead, red + blue
accents, flat vector-style scenes drawn in PIL code (not photos).

VERIFIED STORY LIST (re-researched live 5 Dec 2026, 2+ reputable sources
each; every story happened or was first reported Fri 4 Dec 2026 (UTC);
chips give the day of the underlying event where it differs):
 LEADS
 1 Hormuz: IRGC says 3 tankers struck mines; 2 more turned back; no
   ship named, claim unverified (AP/Al Arabiya) — CLAIM.
 2 Kyiv: ballistic missiles hit the capital Fri evening, 4th straight
   day of strikes; day of mourning; Ukraine hit the Sverdlov explosives
   plant overnight (Reuters/Kyiv mayor/Zelenskyy) — CONFIRMED.
 3 Nvidia: -7.8% to $138.81, ~$282bn wiped; 10-Q delayed, material
   control weaknesses disclosed; OpenAI revenue miss (WSJ 3 Dec) hit
   markets Fri; Nasdaq -2.37%, S&P -1.47%; Trump defended Huang
   (Reuters/Semafor/SEC filing) — OFFICIAL.
 ILLUSTRATED SMALL
 4 Sarov blast kills 5 at Russia's nuclear arms centre; blast Thu,
   officials confirm Fri; radiation normal (AP/BBC/RIA) — OFFICIAL.
 5 Papua riots: >=62 killed, 69 hurt, 11,111 evacuated; police toll
   Fri; hoax sparked unrest Tue (Reuters/AP) — OFFICIAL.
 6 Shiveluch volcano erupts 03:51 UTC, ash 10 km, aviation code red
   (Tokyo VAAC/KVERT) — OFFICIAL.
 7 Houthi strike kills Syria's navy chief + 3 officers at a Saudi
   base Thu; Houthis later claimed it (AP/Reuters) — CONFIRMED.
 8 Trump signs 63 pardons/commutations incl. posthumous Billie
   Holiday (1947 narcotics conviction); 9 Clean Air Act cases
   (AP/BBC) — OFFICIAL.
 9 Gukesh-Sindarov Game 9 drawn, 41 moves; Sindarov leads 5.5-3.5;
   Gukesh played 1...g6, Sindarov missed the win (Chess.com/FIDE).
10 Celine Dion announces first UK shows in 8 years: 8-9 Jul 2027,
    BST Hyde Park (BBC) — CONFIRMED.
11 F1 Abu Dhabi: Verstappen tops FP1, Norris FP2; McLaren and Red
    Bull tied for 3rd in constructors (BBC/F1) — OFFICIAL.
12 Cuba: small plane drops anti-government leaflets over Havana;
    Cuba calls it an airspace violation, scrambles jets; US denies
    involvement (AP/BBC) — CONFIRMED.
13 Sara Duterte testifies at her impeachment trial, Day 49; calls
    it politicised; unexplained-wealth charge (AP/SCMP) — OFFICIAL.
14 Botswana Star diamond to tour before it is cut up: the 1,098-carat
    gem, one of the world's largest, tours before being split and
    auctioned (BBC, 4 Dec) — CONFIRMED. [France-Haiti vote REPLACED:
    it was THU 3 Dec, first reading, reported 3 Dec — not 4 Dec news.]
15 Abby Choi: ex-husband, his father and brother jailed for life in
    Hong Kong for the 2023 murder (AFP via France 24) — OFFICIAL.
 TAIL (16-50, each with its source on the image)
16 Fake Burnham-Macron transcript 'a new low' (BBC)  17 Rubio: Russia
   'not serious' about peace (WSJ)  18 Russia expands bases on NATO's
   flank (Reuters)  19 40 nations vow shadow-fleet crackdown (AP)
20 Gaza floods swamp tents; newborn dies of cold; WHO 570+ meningitis
   cases (AP)  21 Eisenkot nears Israeli government deal (AP)
22 Hezbollah backers block Beirut roads (AP)  23 Iran hosts Eurasian
   neighbours' summit (AP)  24 Handala hackers claim US jail data
   theft (Reuters)  25 Haiti, El Salvador forces secure base (Reuters)
26 Congo rebel violence rages on (AP)  27 'Human zoo' remains head
   home after 134 yrs (AP)  28 Trump: Putin won't attend G20 in
   Florida (Reuters)  29 Johnson wins Minnesota recount by 317 (AP)
30 Second judge blocks Trump's arch plan (AP)  31 Young Africans look
   increasingly to China (BBC)  32 US jobs fall 6,000 in November
   (Reuters)  33 OECD lifts 2026 growth call to 3.2% (Reuters)
34 Trump breaks ground on TSMC Arizona phase, $265bn pledge (Reuters)
35 Huang faces House intel panel 10 Dec (Reuters)  36 Bolton jailed
   6 months over classified notes (BBC)  37 Gates: big cyberattacks
   to hit weekly (Axios)  38 HUD probes 28 colleges over housing (AP)
39 Carney unveils climate plan, drops 2030 goal (WSJ)  40 Shipping
   carbon-price talks fail, pushed to 2029 (Reuters)  41 French
   poverty hits record 5.6m people (AP)  42 UNESCO lists empty
   Christmas Eve chair (Reuters)  43 Wall Street to launch all-night
   trading (BBC)  44 Italy win maiden ODI, beat Nepal (Reuters)
45 Odermatt wins Beaver Creek downhill (Reuters)  46 Neutron-star
   pair PSR J0653+0443 defies orbit models (Nature Physics, 4 Dec)
47 House-sized asteroid slips past the Moon (NASA JPL)  48 Mexico
   resort-town mayor arrested (BBC)  49 Tech giants agree 10 AI rules
   after meeting the King (BBC)  50 Yoon's sentence cut to 23 years
   (AFP).

REGIONS (15, summing to 50): Ukraine 1, Russia 3, Middle East 4,
Israel & Gaza 3, United States 14, Europe 6, East Asia 3, Southeast
Asia 2, South Asia 1, Africa 4, Latin America 2, Caribbean 2,
Canada 1, Space 1, Global 3.
FIELDS (31): War, Energy, Security, Disaster, Unrest, Justice, Chess,
Music, Motorsport, Politics, History, Diplomacy, Defence, Sanctions,
Humanitarian, Health, Cyber, Migration, Economy, Technology,
Education, Climate, Environment, Culture, Markets, Science, Space,
Crime, Cricket, Skiing, Finance.

DROPPED / EXCLUDED (see DATE CHECK box on the image):
- Buffett / Caine died 1 Dec: only tributes were 3 Dec news.
- Kim's Beijing visit ENDED 3 Dec (arrived 1 Dec): no 4 Dec development.
- China space-weapon test reported 1 Dec; Pentagon confirmation 2-3 Dec.
- UN Lebanon report published 1 Dec; follow-ups 3 Dec.
- Alaska 7.5 / Mexico 6.8 quakes 29-30 Nov; Mauritania boat toll 224, 2-3 Dec.
- Epstein bill reached Trump's desk 3 Dec; Gaza 500-troop plan announced
  3 Dec (briefing) — today's Gaza news is the floods.
- Gukesh Game 8 (3 Dec): today is Game 9. Nepal flood toll declared 3 Dec.
- Europa Clipper flyby completed 3 Dec 15:14 EST. Bennu phosphorus paper
  published 2 Dec (reported 4 Dec — not a 4 Dec event).
- Gonzalez returned to Venezuela Thu 3 Dec (arrived, AP photo 3 Dec);
  the 4 Dec development is his push for a vote date — not used as a
  lead; the return itself is 3 Dec, so it is NOT in the 50.
- Denmark-France nuclear pact signed 3 Dec; India Lok Sabha expansion
  passed 3 Dec; Ethiopia amendments undated — all excluded.
- France-Haiti vote: National Assembly passed it THU 3 Dec (134-0,
  first reading), reported 3 Dec — NOT 4 Dec news; replaced by the
  Botswana Star diamond (BBC, 4 Dec).

Verification tags: OFFICIAL = an authority's own word/count; CONFIRMED =
two or more outlets; REPORTED = one outlet/monitor; CLAIM = one side's
word, unverified. Chips: THU/TUE/etc = day of the underlying event where
it differs from Friday 4 Dec (UTC).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 242, 231)
NAVY = (20, 33, 61)
NAVY2 = (30, 48, 88)
RED = (179, 18, 46)
BLUE = (29, 78, 137)
INK = (26, 26, 26)
GREY = (74, 74, 68)
CARD = (255, 255, 255)
BORDER = (216, 210, 192)
LIGHTBLUE = (220, 233, 242)
LIGHTGREEN = (217, 232, 201)
SAND = (232, 220, 192)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_O = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype(SANS, size)


def wrap(d, text, f, max_w):
    """Word-wrap text to lines that fit max_w; never splits a word."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_lines(d, text, path, size, max_w, max_lines, min_size=10):
    """Shrink font until text wraps to <= max_lines lines; returns (lines, f)."""
    s = size
    while s >= min_size:
        f = font(path, s)
        lines = wrap(d, text, f, max_w)
        if len(lines) <= max_lines:
            return lines, f
        s -= 1
    f = font(path, min_size)
    lines = wrap(d, text, f, max_w)
    while len(lines) > max_lines:
        lines = lines[:-1]
    return lines, f


def fit_one_line(d, text, path, size, max_w, min_size=9):
    """One line that fits: shrink font, then cut at a word boundary + ellipsis."""
    s = size
    while s >= min_size:
        f = font(path, s)
        if d.textlength(text, font=f) <= max_w:
            return text, f
        s -= 1
    f = font(path, min_size)
    words = text.split()
    out = ""
    for w_ in words:
        t = (out + " " + w_).strip()
        if d.textlength(t + " ...", font=f) <= max_w:
            out = t
        else:
            break
    return (out + " ...") if out else text[:12] + " ...", f


TAG_STYLE = {
    "OFFICIAL": ((30, 122, 52), (223, 242, 227)),
    "CONFIRMED": ((29, 78, 137), (220, 232, 245)),
    "REPORTED": ((90, 90, 90), (232, 232, 232)),
    "CLAIM": ((180, 83, 9), (253, 232, 200)),
}


def draw_tag(d, x, y, tag, size=10):
    fg, bg = TAG_STYLE[tag]
    f = font(SANS_B, size)
    tw = d.textlength(tag, font=f)
    pad = 5
    d.rounded_rectangle([x, y, x + tw + pad * 2, y + size + 7],
                        radius=3, fill=bg, outline=fg, width=1)
    d.text((x + pad, y + 3), tag, font=f, fill=fg)
    return x + tw + pad * 2


def draw_badge(d, x, y, n, r=11, fill=RED):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=(255, 255, 255), width=2)
    f = font(SANS_B, 13 if n < 10 else 11)
    t = str(n)
    d.text((x - d.textlength(t, font=f) / 2, y - 7 if n < 10 else y - 6),
           t, font=f, fill=(255, 255, 255))


def draw_chip(d, x, y, chip):
    f = font(SANS_B, 9)
    tw = d.textlength(chip, font=f)
    d.rounded_rectangle([x, y, x + tw + 8, y + 13], radius=3, fill=NAVY)
    d.text((x + 4, y + 2), chip, font=f, fill=(255, 255, 255))
    return x + tw + 8


# ---------------------------------------------------------------- data
STATS = [
    ("3", "TANKERS HIT IN HORMUZ"),
    ("62", "DEAD IN PAPUA RIOTS"),
    ("5", "KILLED AT SAROV"),
    ("-7.8%", "NVIDIA'S DAY"),
    ("63", "PARDONS SIGNED"),
    ("5.5-3.5", "SINDAROV LEADS GUKESH"),
]

REGIONS = [
    ("UKRAINE", 1), ("RUSSIA", 3), ("MIDDLE EAST", 4), ("ISRAEL & GAZA", 3),
    ("UNITED STATES", 14), ("EUROPE", 6), ("E. ASIA", 3), ("S.E. ASIA", 2),
    ("S. ASIA", 1), ("AFRICA", 4), ("LATIN AMERICA", 2), ("CARIBBEAN", 2),
    ("CANADA", 1), ("SPACE", 1), ("GLOBAL", 3),
]

UTC_STRIP = [
    ("03:51 UTC", "Shiveluch erupts, ash 10 km"),
    ("09:30 UTC", "Verstappen tops Abu Dhabi FP1"),
    ("12:00 UTC", "Celine Dion announces UK shows"),
    ("13:30 UTC", "US jobs: -6,000 in November"),
    ("14:00 UTC", "Gukesh-Sindarov Game 9 begins"),
    ("21:00 UTC", "Nvidia closes -7.8% at $138.81"),
]

TOP3 = [
    dict(n=1, scene="hormuz", tag="CLAIM", chip=None,
         kicker="MIDDLE EAST \u00b7 HORMUZ \u2014 ENERGY",
         headline="Three tankers hit by mines in the Strait of Hormuz",
         deck="The IRGC says 3 tankers struck mines; 2 more turned back. "
              "No ship is named; the claim is unverified.",
         stat="3 TANKERS", statlabel="HIT, SAYS THE IRGC",
         why="WHY IT MATTERS: The world's busiest oil chokepoint is back "
             "on edge; Brent and shipping rates move on the claim alone.",
         source="AP \u00b7 Al Arabiya"),
    dict(n=2, scene="kyiv", tag="CONFIRMED", chip=None,
         kicker="EUROPE \u00b7 UKRAINE \u2014 WAR",
         headline="Ballistic missiles hit Kyiv on a fourth day of strikes",
         deck="A Friday-evening attack follows a day of mourning; the mayor "
              "says the city will not be broken.",
         stat="4TH DAY", statlabel="OF STRIKES ON KYIV",
         why="WHY IT MATTERS: Russia now hits power, bridges and opera "
             "houses; Ukraine hit the Sverdlov plant in reply.",
         source="Reuters \u00b7 Kyiv mayor"),
    dict(n=3, scene="nvidia", tag="OFFICIAL", chip=None,
         kicker="USA \u00b7 MARKETS \u2014 TECHNOLOGY",
         headline="Nvidia sheds $282bn as its filing slips and AI wobbles",
         deck="Shares closed -7.8% at $138.81 after the 10-Q delay and an "
              "OpenAI revenue miss; the Nasdaq fell 2.4%.",
         stat="$282BN", statlabel="WIPED IN ONE DAY",
         why="WHY IT MATTERS: The AI trade's biggest stress test yet; "
             "Trump defended CEO Jensen Huang the same day.",
         source="Reuters \u00b7 Semafor \u00b7 SEC filing"),
]

SMALL = [
    dict(n=4, scene="sarov", tag="OFFICIAL", chip="THU",
         kicker="RUSSIA \u00b7 SAROV \u2014 SECURITY",
         headline="Blast kills 5 at Russia's nuclear arms centre",
         summary="A powder charge detonated Thu; radiation normal, no "
                 "public threat.",
         source="AP \u00b7 BBC"),
    dict(n=5, scene="papua", tag="OFFICIAL", chip=None,
         kicker="S.E. ASIA \u00b7 PAPUA \u2014 UNREST",
         headline="At least 62 killed in Papua riots",
         summary="Police raise the toll Fri; 69 hurt, 11,111 fled after a "
                 "hoax sparked unrest Tue.",
         source="Reuters \u00b7 AP"),
    dict(n=6, scene="volcano", tag="OFFICIAL", chip=None,
         kicker="RUSSIA \u00b7 KAMCHATKA",
         headline="Shiveluch volcano erupts; ash hits 10 km",
         summary="Ash column rose 03:51 UTC; aviation alert raised to red, "
                 "the highest level.",
         source="Tokyo VAAC \u00b7 KVERT"),
    dict(n=7, scene="houthi", tag="CONFIRMED", chip="THU",
         kicker="MIDEAST \u00b7 SAUDI ARABIA",
         headline="Houthi strike kills Syria's navy chief",
         summary="Four senior Syrian officers killed at a Saudi base Thu; "
                 "Houthis claimed it.",
         source="AP \u00b7 Reuters"),
    dict(n=8, scene="pardons", tag="OFFICIAL", chip=None,
         kicker="USA \u00b7 WASHINGTON \u2014 JUSTICE",
         headline="63 pardons signed, incl. Billie Holiday",
         summary="Posthumous pardon for the jazz legend, convicted 1947; "
                 "9 Clean Air Act cases.",
         source="AP \u00b7 BBC"),
    dict(n=9, scene="chess", tag="OFFICIAL", chip=None,
         kicker="EUROPE \u00b7 GENEVA \u2014 CHESS",
         headline="Game 9 drawn; Sindarov leads 5.5-3.5",
         summary="Gukesh's 1...g6 gamble nearly backfired; Sindarov missed "
                 "the win in time.",
         source="Chess.com \u00b7 FIDE"),
    dict(n=10, scene="celine", tag="CONFIRMED", chip=None,
         kicker="EUROPE \u00b7 LONDON \u2014 MUSIC",
         headline="Celine Dion's first UK shows in 8 years",
         summary="Two BST Hyde Park nights, 8-9 July 2027; her first UK "
                 "concerts since 2019.",
         source="BBC \u00b7 BST Hyde Park"),
    dict(n=11, scene="f1", tag="OFFICIAL", chip=None,
         kicker="MIDEAST \u00b7 ABU DHABI",
         headline="Norris tops FP2 as title fight goes to the wire",
         summary="Verstappen led FP1; McLaren and Red Bull are tied for "
                 "3rd in constructors.",
         source="BBC \u00b7 F1"),
    dict(n=12, scene="cuba", tag="CONFIRMED", chip=None,
         kicker="CARIBBEAN \u00b7 HAVANA",
         headline="Leaflet plane drops flyers over Havana",
         summary="Cuba calls it an airspace violation and scrambles jets; "
                 "the US denies involvement.",
         source="AP \u00b7 BBC"),
    dict(n=13, scene="duterte", tag="OFFICIAL", chip=None,
         kicker="S.E. ASIA \u00b7 MANILA \u2014 JUSTICE",
         headline="Duterte testifies at her impeachment trial",
         summary="The vice-president calls the case politicised on Day 49; "
                 "wealth charges are central.",
         source="AP \u00b7 SCMP"),
    dict(n=14, scene="diamond", tag="CONFIRMED", chip=None,
         kicker="AFRICA \u00b7 BOTSWANA \u2014 CULTURE",
         headline="Botswana's Star diamond tours",
         summary="The 1,098-carat gem tours the world before being split "
                 "up and auctioned.",
         source="BBC"),
    dict(n=15, scene="choi", tag="OFFICIAL", chip=None,
         kicker="E. ASIA \u00b7 HONG KONG \u2014 JUSTICE",
         headline="Choi's ex-husband jailed for life",
         summary="Abby Choi's ex-husband, father and brother get life for "
                 "the 2023 murder.",
         source="AFP \u00b7 France 24"),
]

TAIL = [
    (16, "Fake Burnham-Macron transcript", "BBC", None),
    (17, "Rubio: Russia 'not serious' on peace", "WSJ", None),
    (18, "Russia expands bases on NATO's flank", "Reuters", None),
    (19, "40 nations vow shadow-fleet crackdown", "AP", None),
    (20, "Gaza floods; newborn dies of cold", "AP", None),
    (21, "Eisenkot nears Israeli govt deal", "AP", None),
    (22, "Hezbollah backers block Beirut roads", "AP", None),
    (23, "Iran hosts Eurasian neighbours' summit", "AP", None),
    (24, "Handala hackers claim US jail theft", "Reuters", None),
    (25, "Haiti, El Salvador secure base", "Reuters", None),
    (26, "Congo rebel violence rages on", "AP", None),
    (27, "'Human zoo' remains head home", "AP", None),
    (28, "Trump: Putin won't attend G20", "Reuters", None),
    (29, "Johnson wins Minnesota recount by 317", "AP", None),
    (30, "Second judge blocks Trump's arch plan", "AP", None),
    (31, "Young Africans look increasingly to China", "BBC", None),
    (32, "US jobs fall 6,000 in November", "Reuters", None),
    (33, "OECD lifts 2026 growth call to 3.2%", "Reuters", None),
    (34, "TSMC Arizona phase breaks ground", "Reuters", None),
    (35, "Huang faces House panel 10 Dec", "Reuters", None),
    (36, "Bolton jailed 6 months", "BBC", None),
    (37, "Gates: big cyberattacks to hit weekly", "Axios", None),
    (38, "HUD probes 28 colleges over housing", "AP", None),
    (39, "Carney drops 2030 climate goal", "WSJ", None),
    (40, "Shipping carbon-price talks fail", "Reuters", None),
    (41, "French poverty hits record 5.6m people", "AP", None),
    (42, "Empty Christmas Eve chair listed", "Reuters", None),
    (43, "Wall Street to launch all-night trading", "BBC", None),
    (44, "Italy win maiden ODI, beat Nepal", "Reuters", None),
    (45, "Odermatt wins Beaver Creek downhill", "Reuters", None),
    (46, "Neutron-star pair found", "Nature Phys.", None),
    (47, "Asteroid slips past the Moon", "NASA JPL", None),
    (48, "Mexico resort-town mayor arrested", "BBC", None),
    (49, "Tech giants agree 10 AI rules", "BBC", None),
    (50, "Yoon's sentence cut to 23 years", "AFP", None),
]

PINS = [
    (1, 56.5, 26.5, "HORMUZ \u2014 3 TANKERS"),
    (2, 30.5, 50.4, "KYIV \u2014 MISSILES"),
    (3, -121.9, 37.4, "SANTA CLARA \u2014 NVIDIA"),
    (4, 43.3, 54.9, "SAROV \u2014 5 KILLED"),
    (5, 140.7, -2.5, "PAPUA \u2014 62 DEAD"),
    (6, 161.4, 56.6, "KAMCHATKA \u2014 VOLCANO"),
    (7, 42.5, 16.9, "S. SAUDI \u2014 NAVY CHIEF"),
    (8, -77.0, 38.9, "D.C. \u2014 63 PARDONS"),
    (9, 6.1, 46.2, "GENEVA \u2014 GAME 9 DRAW"),
    (10, -0.1, 51.5, "LONDON \u2014 CELINE"),
    (11, 54.4, 24.5, "ABU DHABI \u2014 F1"),
    (12, -82.4, 23.1, "HAVANA \u2014 LEAFLETS"),
    (13, 121.0, 14.6, "MANILA \u2014 DUTERTE"),
    (14, 25.9, -24.6, "BOTSWANA \u2014 DIAMOND"),
    (15, 114.2, 22.3, "HONG KONG \u2014 CHOI"),
]

DATE_CHECK = ("DATE CHECK \u2014 LEFT OUT ON PURPOSE: Buffett died 1 Dec "
    "\u00b7 Caine died 1 Dec \u00b7 Kim's visit ended 3 Dec \u00b7 China "
    "space test 1 Dec \u00b7 UN report 1 Dec \u00b7 Alaska & Mexico quakes "
    "29\u201330 Nov \u00b7 Mauritania toll 224, 2\u20133 Dec \u00b7 Epstein "
    "bill 3 Dec \u00b7 Game 8 on 3 Dec (today: Game 9) \u00b7 Nepal toll "
    "3 Dec \u00b7 Gaza 500-troop plan 3 Dec (today: the floods) \u00b7 "
    "Clipper flyby 3 Dec \u00b7 Bennu paper 2 Dec.")


# ---------------------------------------------------------------- scenes
def _sky(d, x, y, w, h, top, bot):
    d.rectangle([x, y, x + w, y + h], fill=top)
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=bot)


def _sun(d, x, y, r, c=(255, 200, 60)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=c)


def paint_scene(d, key, x, y, w, h):
    """Flat vector-style drawn scene for one story, in the box (x,y,w,h)."""
    if key == "hormuz":
        _sky(d, x, y, w, h, (200, 225, 240), (60, 120, 160))
        d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(40, 100, 140))
        d.rectangle([x + w * 0.10, y + h * 0.42, x + w * 0.75, y + h * 0.62],
                    fill=(120, 60, 40))
        d.rectangle([x + w * 0.62, y + h * 0.22, x + w * 0.72, y + h * 0.42],
                    fill=(150, 150, 150))
        d.rectangle([x + w * 0.78, y + h * 0.30, x + w * 0.84, y + h * 0.62],
                    fill=(255, 255, 255))
        d.polygon([(x + w * 0.18, y + h * 0.42), (x + w * 0.26, y + h * 0.15),
                   (x + w * 0.34, y + h * 0.42)], fill=(255, 140, 30))
        d.polygon([(x + w * 0.30, y + h * 0.42), (x + w * 0.38, y + h * 0.20),
                   (x + w * 0.46, y + h * 0.42)], fill=(255, 200, 60))
        for i in range(3):
            d.arc([x + w * (0.05 + i * 0.3), y + h * 0.72,
                   x + w * (0.25 + i * 0.3), y + h * 0.95],
                  0, 180, fill=(200, 230, 245), width=3)
        # three mines on the water
        for mx in (0.55, 0.68, 0.86):
            cx, cy = x + w * mx, y + h * 0.70
            d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(30, 30, 30))
            d.line([cx - 7, cy, cx + 7, cy], fill=(30, 30, 30), width=2)
            d.line([cx, cy - 7, cx, cy + 7], fill=(30, 30, 30), width=2)
    elif key == "kyiv":
        _sky(d, x, y, w, h, (18, 24, 52), (40, 48, 80))
        for sx, sy in [(0.15, 0.2), (0.4, 0.12), (0.65, 0.25), (0.85, 0.15)]:
            d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2,
                       y + h * sy + 2], fill=(255, 255, 255))
        d.rectangle([x + w * 0.08, y + h * 0.45, x + w * 0.22, y + h * 0.85],
                    fill=(70, 75, 100))
        d.rectangle([x + w * 0.28, y + h * 0.35, x + w * 0.44, y + h * 0.85],
                    fill=(85, 90, 120))
        d.ellipse([x + w * 0.30, y + h * 0.25, x + w * 0.42, y + h * 0.37],
                  fill=(120, 125, 150))
        d.rectangle([x + w * 0.55, y + h * 0.55, x + w * 0.75, y + h * 0.85],
                    fill=(70, 75, 100))
        cx, cy = x + w * 0.80, y + h * 0.30
        for ang in range(0, 360, 30):
            r1, r2 = min(w * 0.04, h * 0.10), min(w * 0.13, h * 0.30)
            d.line([cx + r1 * math.cos(math.radians(ang)),
                    cy + r1 * math.sin(math.radians(ang)),
                    cx + r2 * math.cos(math.radians(ang)),
                    cy + r2 * math.sin(math.radians(ang))],
                   fill=(255, 150, 40), width=4)
        d.ellipse([cx - w * 0.05, cy - w * 0.05, cx + w * 0.05, cy + w * 0.05],
                  fill=(255, 200, 60))
        d.ellipse([cx - w * 0.02, cy + h * 0.10, cx + w * 0.08, cy + h * 0.22],
                  fill=(120, 120, 130))
        d.ellipse([cx - w * 0.10, cy + h * 0.14, cx - w * 0.01, cy + h * 0.26],
                  fill=(100, 100, 110))
        d.rectangle([x, y + h * 0.85, x + w, y + h], fill=(25, 25, 35))
    elif key == "nvidia":
        _sky(d, x, y, w, h, (15, 20, 45), (30, 40, 70))
        for sx, sy in [(0.1, 0.15), (0.3, 0.3), (0.7, 0.1), (0.9, 0.35)]:
            d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2,
                       y + h * sy + 2], fill=(255, 255, 255))
        # green chip
        d.rectangle([x + w * 0.28, y + h * 0.30, x + w * 0.62, y + h * 0.78],
                    fill=(20, 60, 40), outline=(120, 200, 120), width=2)
        for i in range(3):
            for j in range(3):
                d.rectangle([x + w * (0.34 + i * 0.10), y + h * (0.37 + j * 0.12),
                             x + w * (0.41 + i * 0.10), y + h * (0.44 + j * 0.12)],
                            fill=(120, 200, 120))
        # falling red chart line
        d.line([x + w * 0.66, y + h * 0.18, x + w * 0.78, y + h * 0.35,
                x + w * 0.86, y + h * 0.32, x + w * 0.96, y + h * 0.68],
               fill=RED, width=4)
        d.polygon([(x + w * 0.96, y + h * 0.68), (x + w * 0.90, y + h * 0.60),
                   (x + w * 0.92, y + h * 0.72)], fill=RED)
        d.line([x + w * 0.06, y + h * 0.85, x + w * 0.94, y + h * 0.85],
               fill=(120, 130, 150), width=2)
    elif key == "sarov":
        _sky(d, x, y, w, h, (190, 215, 235), (210, 220, 225))
        # nuclear facility: blocky building + dome + blast cloud
        d.rectangle([x + w * 0.12, y + h * 0.40, x + w * 0.55, y + h * 0.85],
                    fill=(140, 175, 205))
        for r in range(3):
            for c in range(3):
                d.rectangle([x + w * (0.16 + c * 0.12),
                             y + h * (0.46 + r * 0.12),
                             x + w * (0.23 + c * 0.12),
                             y + h * (0.53 + r * 0.12)],
                            fill=(220, 235, 245))
        d.ellipse([x + w * 0.58, y + h * 0.45, x + w * 0.90, y + h * 0.85],
                  fill=(180, 180, 180))
        d.rectangle([x + w * 0.60, y + h * 0.60, x + w * 0.88, y + h * 0.85],
                    fill=(150, 150, 150))
        cx, cy = x + w * 0.74, y + h * 0.28
        for ang in range(0, 360, 45):
            r1, r2 = min(w * 0.03, h * 0.06), min(w * 0.12, h * 0.26)
            d.line([cx + r1 * math.cos(math.radians(ang)),
                    cy + r1 * math.sin(math.radians(ang)),
                    cx + r2 * math.cos(math.radians(ang)),
                    cy + r2 * math.sin(math.radians(ang))],
                   fill=(255, 150, 40), width=4)
        d.ellipse([cx - w * 0.05, cy - w * 0.05, cx + w * 0.05, cy + w * 0.05],
                  fill=(255, 200, 60))
        d.ellipse([cx - w * 0.10, cy + h * 0.12, cx + w * 0.02, cy + h * 0.24],
                  fill=(110, 110, 110))
        d.rectangle([x, y + h * 0.85, x + w, y + h], fill=(25, 25, 35))
    elif key == "papua":
        _sky(d, x, y, w, h, (235, 215, 180), (220, 190, 150))
        # street + buildings + smoke plume + crowd silhouettes
        d.rectangle([x + w * 0.08, y + h * 0.35, x + w * 0.30, y + h * 0.75],
                    fill=(170, 140, 100))
        d.rectangle([x + w * 0.36, y + h * 0.25, x + w * 0.58, y + h * 0.75],
                    fill=(150, 120, 90))
        d.rectangle([x + w * 0.64, y + h * 0.40, x + w * 0.88, y + h * 0.75],
                    fill=(170, 140, 100))
        d.ellipse([x + w * 0.70, y + h * 0.10, x + w * 0.86, y + h * 0.30],
                  fill=(90, 90, 90))
        d.ellipse([x + w * 0.76, y + h * 0.02, x + w * 0.92, y + h * 0.20],
                  fill=(110, 110, 110))
        d.rectangle([x, y + h * 0.75, x + w, y + h], fill=(60, 55, 50))
        for i in range(5):
            px = x + w * (0.12 + i * 0.18)
            d.ellipse([px, y + h * 0.62, px + w * 0.06, y + h * 0.70],
                      fill=(30, 30, 30))
            d.rectangle([px + w * 0.01, y + h * 0.70, px + w * 0.05,
                         y + h * 0.88], fill=(30, 30, 30))
    elif key == "volcano":
        _sky(d, x, y, w, h, (200, 215, 235), (230, 225, 215))
        # cone + ash column + red alert triangle
        d.polygon([(x + w * 0.08, y + h * 0.90), (x + w * 0.50, y + h * 0.30),
                   (x + w * 0.92, y + h * 0.90)], fill=(90, 80, 75))
        d.polygon([(x + w * 0.42, y + h * 0.42), (x + w * 0.50, y + h * 0.30),
                   (x + w * 0.58, y + h * 0.42)], fill=(255, 255, 255))
        d.polygon([(x + w * 0.46, y + h * 0.30), (x + w * 0.50, y + h * 0.05),
                   (x + w * 0.54, y + h * 0.30)], fill=(255, 140, 30))
        d.ellipse([x + w * 0.40, y + h * 0.08, x + w * 0.60, y + h * 0.26],
                  fill=(120, 110, 105))
        d.ellipse([x + w * 0.34, y + h * 0.02, x + w * 0.66, y + h * 0.18],
                  fill=(140, 130, 125))
        d.rectangle([x, y + h * 0.90, x + w, y + h], fill=(70, 65, 60))
        # lava flow down the cone
        d.line([x + w * 0.50, y + h * 0.30, x + w * 0.44, y + h * 0.70,
                x + w * 0.52, y + h * 0.88], fill=(255, 100, 30), width=4)
    elif key == "houthi":
        _sky(d, x, y, w, h, (200, 225, 240), (60, 120, 160))
        d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(40, 100, 140))
        # naval base on the shore
        d.rectangle([x + w * 0.06, y + h * 0.45, x + w * 0.30, y + h * 0.62],
                    fill=(120, 120, 120))
        d.rectangle([x + w * 0.10, y + h * 0.30, x + w * 0.14, y + h * 0.45],
                    fill=(100, 100, 100))
        # warship at sea
        d.rectangle([x + w * 0.45, y + h * 0.45, x + w * 0.85, y + h * 0.62],
                    fill=(90, 90, 90))
        d.rectangle([x + w * 0.62, y + h * 0.28, x + w * 0.70, y + h * 0.45],
                    fill=(120, 120, 120))
        # explosion plume over the ship
        cx, cy = x + w * 0.65, y + h * 0.20
        for ang in range(0, 360, 45):
            r1, r2 = min(w * 0.03, h * 0.06), min(w * 0.10, h * 0.22)
            d.line([cx + r1 * math.cos(math.radians(ang)),
                    cy + r1 * math.sin(math.radians(ang)),
                    cx + r2 * math.cos(math.radians(ang)),
                    cy + r2 * math.sin(math.radians(ang))],
                   fill=(255, 150, 40), width=4)
        d.ellipse([cx - w * 0.04, cy - w * 0.04, cx + w * 0.04, cy + w * 0.04],
                  fill=(255, 200, 60))
        # incoming missile streak
        d.line([x + w * 0.90, y + h * 0.05, x + w * 0.72, y + h * 0.18],
               fill=(255, 255, 255), width=3)
    elif key == "pardons":
        _sky(d, x, y, w, h, (200, 215, 235), (230, 230, 225))
        # desk + document with red seal + quill
        d.rectangle([x + w * 0.10, y + h * 0.55, x + w * 0.90, y + h * 0.85],
                    fill=(240, 240, 235))
        d.rectangle([x + w * 0.18, y + h * 0.18, x + w * 0.62, y + h * 0.80],
                    fill=(255, 255, 255), outline=NAVY, width=2)
        for i in range(4):
            d.line([x + w * 0.23, y + h * (0.28 + i * 0.10),
                    x + w * 0.57, y + h * (0.28 + i * 0.10)],
                   fill=GREY, width=2)
        d.ellipse([x + w * 0.62, y + h * 0.55, x + w * 0.82, y + h * 0.78],
                  fill=RED, outline=(140, 10, 30), width=2)
        f = font(SANS_B, max(10, int(h * 0.16)))
        d.text((x + w * 0.66, y + h * 0.62), "63", font=f, fill=(255, 255, 255))
        d.line([x + w * 0.78, y + h * 0.15, x + w * 0.92, y + h * 0.45],
               fill=(60, 60, 60), width=3)
        d.ellipse([x + w * 0.86, y + h * 0.08, x + w * 0.96, y + h * 0.20],
                  fill=(255, 255, 255), outline=NAVY, width=2)
    elif key == "chess":
        d.rectangle([x, y, x + w, y + h], fill=(245, 235, 210))
        sq = min(w / 8, h / 4)
        bw, bh = sq * 8, sq * 4
        bx, by = x + 6, y + (h - bh) / 2
        d.rectangle([bx, by, bx + bw, by + bh], fill=(240, 220, 180),
                    outline=(60, 50, 40), width=2)
        for r in range(4):
            for c in range(8):
                if (r + c) % 2 == 0:
                    d.rectangle([bx + c * sq, by + r * sq,
                                 bx + (c + 1) * sq, by + (r + 1) * sq],
                                fill=(60, 50, 40))
        kx = bx + bw + 14
        d.ellipse([kx, y + h * 0.30, kx + w * 0.13, y + h * 0.75],
                  fill=(255, 255, 255), outline=NAVY, width=3)
        d.rectangle([kx + w * 0.03, y + h * 0.18, kx + w * 0.10, y + h * 0.32],
                    fill=(255, 255, 255), outline=NAVY, width=3)
        d.polygon([(kx + w * 0.015, y + h * 0.18),
                   (kx + w * 0.065, y + h * 0.08),
                   (kx + w * 0.115, y + h * 0.18)], fill=(255, 255, 255),
                  outline=NAVY)
        d.ellipse([kx + w * 0.16, y + h * 0.45, kx + w * 0.27, y + h * 0.75],
                  fill=NAVY)
        d.rectangle([kx + w * 0.185, y + h * 0.35, kx + w * 0.245,
                     y + h * 0.47], fill=NAVY)
        d.polygon([(kx + w * 0.17, y + h * 0.35),
                   (kx + w * 0.215, y + h * 0.26),
                   (kx + w * 0.26, y + h * 0.35)], fill=NAVY)
    elif key == "celine":
        _sky(d, x, y, w, h, (25, 20, 50), (60, 40, 80))
        # stage lights + microphone + London tower silhouette
        for lx, col in [(0.15, (255, 220, 100)), (0.5, (255, 150, 150)),
                        (0.85, (150, 200, 255))]:
            cx = x + w * lx
            d.polygon([(cx - w * 0.03, y), (cx + w * 0.03, y),
                       (cx + w * 0.10, y + h * 0.55),
                       (cx - w * 0.10, y + h * 0.55)], fill=col)
        d.rectangle([x + w * 0.10, y + h * 0.55, x + w * 0.14, y + h * 0.90],
                    fill=(20, 20, 30))
        d.rectangle([x + w * 0.10, y + h * 0.40, x + w * 0.14, y + h * 0.55],
                    fill=(20, 20, 30))
        d.polygon([(x + w * 0.10, y + h * 0.40), (x + w * 0.14, y + h * 0.40),
                   (x + w * 0.12, y + h * 0.30)], fill=(20, 20, 30))
        # microphone on a stand
        mx = x + w * 0.55
        d.ellipse([mx - w * 0.05, y + h * 0.30, mx + w * 0.05, y + h * 0.48],
                  fill=(200, 200, 210), outline=NAVY, width=2)
        d.line([mx, y + h * 0.48, mx, y + h * 0.90], fill=(40, 40, 40), width=3)
        d.ellipse([mx - w * 0.03, y + h * 0.88, mx + w * 0.03, y + h * 0.94],
                  fill=(40, 40, 40))
        # stage floor
        d.rectangle([x, y + h * 0.90, x + w, y + h], fill=(15, 12, 30))
    elif key == "f1":
        _sky(d, x, y, w, h, (190, 220, 240), (210, 220, 230))
        # track + race car + chequered flag
        d.rectangle([x, y + h * 0.60, x + w, y + h * 0.85], fill=(60, 60, 60))
        for i in range(8):
            d.line([x + w * i / 7, y + h * 0.72, x + w * (i + 0.5) / 7,
                    y + h * 0.72], fill=(255, 255, 255), width=2)
        # car body
        d.polygon([(x + w * 0.20, y + h * 0.58), (x + w * 0.30, y + h * 0.42),
                   (x + w * 0.62, y + h * 0.42), (x + w * 0.72, y + h * 0.58)],
                  fill=RED)
        d.rectangle([x + w * 0.14, y + h * 0.55, x + w * 0.80, y + h * 0.66],
                    fill=RED)
        d.ellipse([x + w * 0.22, y + h * 0.60, x + w * 0.34, y + h * 0.74],
                  fill=(20, 20, 20))
        d.ellipse([x + w * 0.60, y + h * 0.60, x + w * 0.72, y + h * 0.74],
                  fill=(20, 20, 20))
        d.rectangle([x + w * 0.38, y + h * 0.46, x + w * 0.52, y + h * 0.56],
                    fill=(200, 230, 245))
        # chequered flag
        fx = x + w * 0.84
        d.line([fx, y + h * 0.10, fx, y + h * 0.55], fill=(60, 60, 60), width=3)
        for r in range(3):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([fx + c * 6, y + h * 0.10 + r * 6,
                                 fx + (c + 1) * 6, y + h * 0.10 + (r + 1) * 6],
                                fill=(20, 20, 20))
    elif key == "cuba":
        _sky(d, x, y, w, h, (190, 220, 240), (120, 180, 210))
        # island + sea + small plane dropping leaflets
        d.rectangle([x, y + h * 0.70, x + w, y + h], fill=(50, 120, 160))
        d.ellipse([x + w * 0.10, y + h * 0.55, x + w * 0.90, y + h * 0.80],
                  fill=(120, 170, 90))
        d.polygon([(x + w * 0.30, y + h * 0.62), (x + w * 0.38, y + h * 0.35),
                   (x + w * 0.46, y + h * 0.62)], fill=(90, 140, 80))
        # plane
        px, py = x + w * 0.62, y + h * 0.22
        d.ellipse([px - w * 0.12, py - h * 0.06, px + w * 0.12, py + h * 0.06],
                  fill=(255, 255, 255), outline=NAVY, width=2)
        d.polygon([(px + w * 0.06, py), (px + w * 0.16, py - h * 0.10),
                   (px + w * 0.16, py + h * 0.02)], fill=(200, 200, 200))
        # falling leaflets
        for i, (lx, ly) in enumerate([(0.55, 0.38), (0.62, 0.45), (0.70, 0.40),
                                      (0.58, 0.55), (0.68, 0.58)]):
            d.rectangle([x + w * lx, y + h * ly, x + w * lx + 6,
                         y + h * ly + 4], fill=(255, 255, 255),
                        outline=GREY)
    elif key == "duterte":
        _sky(d, x, y, w, h, (220, 210, 190), (200, 185, 160))
        # courtroom: bench, flag, gavel
        d.rectangle([x + w * 0.10, y + h * 0.45, x + w * 0.90, y + h * 0.80],
                    fill=(140, 100, 60))
        d.rectangle([x + w * 0.14, y + h * 0.50, x + w * 0.86, y + h * 0.56],
                    fill=(120, 85, 50))
        d.rectangle([x + w * 0.16, y + h * 0.10, x + w * 0.34, y + h * 0.40],
                    fill=(0, 56, 168))
        d.ellipse([x + w * 0.21, y + h * 0.20, x + w * 0.29, y + h * 0.30],
                  fill=(255, 255, 255))
        d.rectangle([x + w * 0.16, y + h * 0.32, x + w * 0.34, y + h * 0.40],
                    fill=(206, 17, 38))
        # witness stand + gavel
        d.rectangle([x + w * 0.55, y + h * 0.55, x + w * 0.85, y + h * 0.80],
                    fill=(180, 140, 90), outline=(100, 70, 40), width=2)
        d.rectangle([x + w * 0.60, y + h * 0.30, x + w * 0.80, y + h * 0.40],
                    fill=(90, 60, 40))
        d.line([x + w * 0.70, y + h * 0.30, x + w * 0.70, y + h * 0.15],
               fill=(90, 60, 40), width=3)
        d.rectangle([x, y + h * 0.80, x + w, y + h], fill=(90, 75, 60))
    elif key == "haiti":
        _sky(d, x, y, w, h, (210, 220, 235), (230, 225, 210))
        # two flags + scroll document
        d.line([x + w * 0.20, y + h * 0.15, x + w * 0.20, y + h * 0.80],
               fill=(60, 60, 60), width=3)
        d.rectangle([x + w * 0.20, y + h * 0.15, x + w * 0.42, y + h * 0.28],
                    fill=(0, 85, 164))
        d.rectangle([x + w * 0.20, y + h * 0.28, x + w * 0.42, y + h * 0.41],
                    fill=(255, 255, 255))
        d.rectangle([x + w * 0.20, y + h * 0.41, x + w * 0.42, y + h * 0.54],
                    fill=(239, 65, 53))
        d.line([x + w * 0.58, y + h * 0.15, x + w * 0.58, y + h * 0.80],
               fill=(60, 60, 60), width=3)
        d.rectangle([x + w * 0.58, y + h * 0.15, x + w * 0.80, y + h * 0.28],
                    fill=(0, 85, 164))
        d.rectangle([x + w * 0.58, y + h * 0.28, x + w * 0.80, y + h * 0.41],
                    fill=(206, 17, 38))
        # scroll at the bottom
        d.rectangle([x + w * 0.25, y + h * 0.62, x + w * 0.75, y + h * 0.88],
                    fill=(255, 255, 255), outline=NAVY, width=2)
        for i in range(3):
            d.line([x + w * 0.30, y + h * (0.68 + i * 0.06),
                    x + w * 0.70, y + h * (0.68 + i * 0.06)],
                   fill=GREY, width=2)
        d.ellipse([x + w * 0.44, y + h * 0.80, x + w * 0.56, y + h * 0.92],
                  fill=RED)
    elif key == "choi":
        _sky(d, x, y, w, h, (200, 210, 225), (220, 215, 205))
        # Hong Kong skyline + court scales
        d.rectangle([x + w * 0.08, y + h * 0.45, x + w * 0.20, y + h * 0.85],
                    fill=(120, 130, 150))
        d.rectangle([x + w * 0.24, y + h * 0.30, x + w * 0.38, y + h * 0.85],
                    fill=(100, 110, 135))
        d.rectangle([x + w * 0.42, y + h * 0.50, x + w * 0.54, y + h * 0.85],
                    fill=(120, 130, 150))
        d.rectangle([x + w * 0.58, y + h * 0.38, x + w * 0.72, y + h * 0.85],
                    fill=(100, 110, 135))
        for i, (bx, bw_) in enumerate([(0.10, 0.08), (0.26, 0.10),
                                       (0.44, 0.08), (0.60, 0.10)]):
            for r in range(3):
                d.rectangle([x + w * (bx + 0.01), y + h * (0.52 + r * 0.10),
                             x + w * (bx + bw_ - 0.01), y + h * (0.58 + r * 0.10)],
                            fill=(255, 240, 180))
        # scales of justice in front
        sx = x + w * 0.82
        d.line([sx, y + h * 0.45, sx, y + h * 0.85], fill=NAVY, width=3)
        d.line([sx - w * 0.10, y + h * 0.48, sx + w * 0.10, y + h * 0.48],
               fill=NAVY, width=3)
        d.polygon([(sx - w * 0.10, y + h * 0.48), (sx - w * 0.06, y + h * 0.62),
                   (sx - w * 0.14, y + h * 0.62)], fill=(200, 170, 60))
        d.polygon([(sx + w * 0.10, y + h * 0.48), (sx + w * 0.06, y + h * 0.62),
                   (sx + w * 0.14, y + h * 0.62)], fill=(200, 170, 60))
        d.rectangle([x, y + h * 0.85, x + w, y + h], fill=(60, 60, 70))
    elif key == "diamond":
        _sky(d, x, y, w, h, (40, 30, 60), (70, 55, 90))
        # faceted gem on a velvet cushion
        cx, cy = x + w * 0.50, y + h * 0.45
        d.polygon([(cx - w * 0.28, cy - h * 0.10), (cx - w * 0.14, cy - h * 0.28),
                   (cx + w * 0.14, cy - h * 0.28), (cx + w * 0.28, cy - h * 0.10),
                   (cx, cy + h * 0.30)], fill=(190, 220, 240),
                  outline=(255, 255, 255))
        d.line([cx - w * 0.28, cy - h * 0.10, cx + w * 0.28, cy - h * 0.10],
               fill=(255, 255, 255), width=2)
        d.line([cx - w * 0.14, cy - h * 0.28, cx - w * 0.08, cy - h * 0.10],
               fill=(255, 255, 255), width=2)
        d.line([cx + w * 0.14, cy - h * 0.28, cx + w * 0.08, cy - h * 0.10],
               fill=(255, 255, 255), width=2)
        d.line([cx, cy - h * 0.28, cx, cy + h * 0.30],
               fill=(255, 255, 255), width=2)
        d.line([cx - w * 0.08, cy - h * 0.10, cx, cy + h * 0.30],
               fill=(255, 255, 255), width=2)
        d.line([cx + w * 0.08, cy - h * 0.10, cx, cy + h * 0.30],
               fill=(255, 255, 255), width=2)
        # sparkles
        for sx, sy in [(0.18, 0.15), (0.82, 0.18), (0.88, 0.55)]:
            px, py = x + w * sx, y + h * sy
            d.line([px - 6, py, px + 6, py], fill=(255, 255, 255), width=2)
            d.line([px, py - 6, px, py + 6], fill=(255, 255, 255), width=2)
        # cushion
        d.polygon([(x + w * 0.15, y + h * 0.82), (x + w * 0.85, y + h * 0.82),
                   (x + w * 0.75, y + h * 0.95), (x + w * 0.25, y + h * 0.95)],
                  fill=(150, 30, 50))
    else:
        _sky(d, x, y, w, h, (210, 220, 230), (200, 205, 210))
        d.ellipse([x + w * 0.3, y + h * 0.3, x + w * 0.7, y + h * 0.7],
                  fill=BLUE)


# ---------------------------------------------------------------- layout
def draw_map(d, x, y, w, h):
    """Stylised world map (equirectangular) with numbered pins + place key."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHTBLUE, outline=BORDER, width=1)
    map_w, map_h = int(w * 0.60), h
    mx, my = x, y

    def px(lon, lat):
        return mx + (lon + 180) / 360 * map_w, my + (90 - lat) / 180 * map_h

    NA = [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80),
          (-85, 73), (-75, 62), (-55, 52), (-60, 45), (-75, 35), (-80, 25),
          (-90, 20), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
          (-150, 60), (-168, 66)]
    SA = [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-40, -10), (-35, -20),
          (-45, -30), (-55, -35), (-65, -45), (-70, -55), (-75, -40),
          (-80, -20), (-80, -5), (-80, 10)]
    AF = [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31),
          (35, 28), (43, 12), (48, 10), (40, 0), (35, -15), (30, -25),
          (20, -35), (15, -30), (12, -18), (9, -2), (9, 4), (-8, 5),
          (-17, 15)]
    EU = [(0, 36), (10, 38), (20, 40), (30, 36), (35, 36), (40, 42),
          (45, 40), (50, 45), (55, 50), (60, 55), (70, 60), (80, 68),
          (90, 72), (100, 75), (110, 73), (120, 72), (130, 70), (140, 72),
          (150, 70), (160, 66), (170, 66), (178, 65), (170, 60), (160, 60),
          (150, 60), (140, 55), (135, 45), (130, 40), (127, 35), (120, 30),
          (110, 25), (105, 20), (100, 15), (95, 10), (90, 15), (85, 20),
          (80, 15), (75, 8), (70, 20), (65, 25), (60, 25), (55, 26),
          (50, 30), (48, 30), (43, 35), (40, 38), (35, 36), (30, 36),
          (25, 35), (20, 40), (15, 43), (10, 44), (5, 43), (0, 40), (0, 36)]
    AU = [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32),
          (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
          (153, -32), (150, -25), (146, -19), (142, -11), (140, -17),
          (135, -12), (130, -13), (125, -14), (120, -20), (113, -22)]
    GL = [(-45, 60), (-40, 65), (-30, 68), (-20, 70), (-25, 75), (-35, 78),
          (-50, 76), (-55, 70), (-45, 60)]
    for poly in (NA, SA, AF, EU, AU, GL):
        d.polygon([px(lon, lat) for lon, lat in poly], fill=LIGHTGREEN,
                  outline=(140, 170, 120))
    for lon, lat, rx, ry in [(-2, 54, 3, 2), (138, 38, 3, 5), (172, -41, 4, 2)]:
        cx, cy = px(lon, lat)
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=LIGHTGREEN)
    for n, lon, lat, _label in PINS:
        cx, cy = px(lon, lat)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        f = font(SANS_B, 9)
        t = str(n)
        d.text((cx - d.textlength(t, font=f) / 2, cy - 5), t, font=f,
               fill=(255, 255, 255))
    # place key, right of the map, 3 columns x 5 rows
    kx = x + map_w + 10
    kw = w - map_w - 10
    f = font(SANS_B, 11)
    d.text((kx, y + 2), "PLACE KEY", font=f, fill=NAVY)
    col_w = kw / 3
    for i, (_n, _lon, _lat, label) in enumerate(PINS):
        col, row = divmod(i, 5)
        tx = kx + col * col_w
        ty = y + 20 + row * 16
        t, ff = fit_one_line(d, f"{_n} {label}", SANS, 10, col_w - 4, 9)
        d.text((tx, ty), t, font=ff, fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 14
    CW = W - 2 * MX

    # (1) banner with counts
    d.rectangle([0, 0, W, 20], fill=NAVY)
    banner = ("50 DATED STORIES  \u00b7  15 REGIONS  \u00b7  31 FIELDS  \u00b7  "
              "EVERY ONE FROM FRIDAY 4 DECEMBER 2026, UTC")
    bf = font(SANS_B, 12)
    d.text(((W - d.textlength(banner, font=bf)) / 2, 3), banner, font=bf,
           fill=(255, 255, 255))

    # (2) masthead
    y = 20
    mf = font(SANS_B, 13)
    t = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(t, font=mf)) / 2, y + 4), t, font=mf, fill=NAVY)
    df = font(SERIF_B, 46)
    t = "Friday 4 December 2026"
    d.text(((W - d.textlength(t, font=df)) / 2, y + 20), t, font=df, fill=INK)
    sf = font(SERIF_I, 17)
    t = ("3 tankers hit in Hormuz  \u00b7  Kyiv struck again  \u00b7  "
         "Nvidia sheds $282bn")
    d.text(((W - d.textlength(t, font=sf)) / 2, y + 70), t, font=sf, fill=RED)

    # (3) six-number stats bar
    y = 104
    box_w = CW / 6
    for i, (num, label) in enumerate(STATS):
        bx = MX + i * box_w
        d.rectangle([bx + 1, y, bx + box_w - 1, y + 38], fill=CARD,
                    outline=BORDER, width=1)
        nf = font(SANS_B, 21)
        d.text((bx + box_w / 2 - d.textlength(num, font=nf) / 2, y + 2),
               num, font=nf, fill=RED if i % 2 == 0 else NAVY)
        lf = font(SANS, 8)
        lw = d.textlength(label, font=lf)
        d.text((bx + box_w / 2 - lw / 2, y + 27), label, font=lf, fill=GREY)

    # (4) region-count strip (two lines: 15 regions)
    y = 142
    d.rectangle([MX, y, MX + CW, y + 26], fill=(232, 226, 205))
    rf = font(SANS_B, 11)
    rt1 = ("REGIONS (15):  UKRAINE 1  \u00b7  RUSSIA 3  \u00b7  MIDDLE EAST 4  "
           "\u00b7  ISRAEL & GAZA 3  \u00b7  UNITED STATES 14  \u00b7  EUROPE 6  "
           "\u00b7  E. ASIA 3  \u00b7  S.E. ASIA 2")
    rt2 = ("S. ASIA 1  \u00b7  AFRICA 4  \u00b7  LATIN AMERICA 2  \u00b7  "
           "CARIBBEAN 2  \u00b7  CANADA 1  \u00b7  SPACE 1  \u00b7  GLOBAL 3  "
           "=  50 STORIES")
    d.text((MX + 6, y + 3), rt1, font=rf, fill=NAVY)
    d.text((MX + 6, y + 14), rt2, font=rf, fill=NAVY)

    # (5) FRIDAY IN UTC strip
    y = 168
    d.rectangle([MX, y, MX + CW, y + 24], fill=NAVY)
    slot_w = CW / 6
    for i, (slot, text) in enumerate(UTC_STRIP):
        sx = MX + i * slot_w
        sf2 = font(SANS_B, 9)
        d.text((sx + 6, y + 2), slot, font=sf2, fill=(255, 200, 60))
        tt, tf = fit_one_line(d, text, SANS, 10, slot_w - 12, 9)
        d.text((sx + 6, y + 12), tt, font=tf, fill=(255, 255, 255))

    # (6) three large top cards (fixed slots, no overlap by construction)
    y = 192
    card_w = (CW - 24) / 3
    card_h = 222
    for i, s in enumerate(TOP3):
        cx0 = MX + i * (card_w + 12)
        d.rectangle([cx0, y, cx0 + card_w, y + card_h], fill=CARD,
                    outline=BORDER, width=1)
        paint_scene(d, s["scene"], cx0 + 1, y + 1, card_w - 2, 78)
        draw_badge(d, cx0 + 16, y + 16, s["n"])
        tx = cx0 + 8
        kf = font(SANS_B, 10)
        d.text((tx, y + 82), s["kicker"], font=kf, fill=RED)
        ty = y + 95
        lines, hf = fit_lines(d, s["headline"], SANS_B, 16, card_w - 16, 2, 13)
        for ln in lines:
            d.text((tx, ty), ln, font=hf, fill=INK)
            ty += 17
        ty = y + 131
        lines, df2 = fit_lines(d, s["deck"], SANS, 12, card_w - 16, 2, 11)
        for ln in lines:
            d.text((tx, ty), ln, font=df2, fill=GREY)
            ty += 13
        # stat strip
        sy = y + 159
        d.rectangle([cx0 + 8, sy, cx0 + card_w - 8, sy + 18], fill=(253, 240, 235),
                    outline=RED, width=1)
        st = f"{s['stat']} \u2014 {s['statlabel']}"
        stt, stf = fit_one_line(d, st, SANS_B, 11, card_w - 24, 9)
        d.text((cx0 + 14, sy + 3), stt, font=stf, fill=RED)
        wy = y + 181
        lines, wf = fit_lines(d, s["why"], SANS_O, 11, card_w - 16, 2, 10)
        for ln in lines:
            d.text((tx, wy), ln, font=wf, fill=NAVY)
            wy += 12
        # source + tag, bottom row
        by = y + 207
        bx2 = draw_tag(d, tx, by, s["tag"], 10)
        if s["chip"]:
            bx2 = draw_chip(d, bx2 + 4, by, s["chip"])
        sf3 = font(SANS, 10)
        d.text((bx2 + 5, by + 2), s["source"], font=sf3, fill=GREY)

    # (7) twelve smaller illustrated cards, 2 rows x 6 (fixed slots)
    y = 422
    sw = (CW - 5 * 8) / 6
    sh = 132
    for idx, s in enumerate(SMALL):
        row, col = divmod(idx, 6)
        cx0 = MX + col * (sw + 8)
        cy0 = y + row * (sh + 8)
        d.rectangle([cx0, cy0, cx0 + sw, cy0 + sh], fill=CARD,
                    outline=BORDER, width=1)
        paint_scene(d, s["scene"], cx0 + 1, cy0 + 1, sw - 2, 40)
        draw_badge(d, cx0 + 14, cy0 + 14, s["n"], r=10)
        kt, kff = fit_one_line(d, s["kicker"], SANS_B, 9, sw - 10, 8)
        d.text((cx0 + 6, cy0 + 43), kt, font=kff, fill=RED)
        ty = cy0 + 55
        lines, hf = fit_lines(d, s["headline"], SANS_B, 12, sw - 12, 2, 11)
        for ln in lines:
            d.text((cx0 + 6, ty), ln, font=hf, fill=INK)
            ty += 13
        ty = cy0 + 83
        lines, sf2 = fit_lines(d, s["summary"], SANS, 11, sw - 12, 3, 10)
        for ln in lines:
            d.text((cx0 + 6, ty), ln, font=sf2, fill=GREY)
            ty += 11
        by = cy0 + 116
        bx2 = draw_tag(d, cx0 + 6, by, s["tag"], 9)
        if s["chip"]:
            bx2 = draw_chip(d, bx2 + 3, by, s["chip"])
        sf3 = font(SANS, 9)
        d.text((bx2 + 4, by + 2), s["source"], font=sf3, fill=GREY)

    # (8) WHERE IT HAPPENED map
    y = 698
    d.text((MX, y), "WHERE IT HAPPENED \u2014 PINS 1\u201315",
           font=font(SANS_B, 13), fill=NAVY)
    draw_map(d, MX, y + 18, CW, 104)

    # (9) ALSO ON FRIDAY tail, 4 columns
    y = 826
    d.text((MX, y), "ALSO ON FRIDAY 4 DECEMBER \u2014 STORIES 16\u201350, "
                    "EACH WITH ITS SOURCE",
           font=font(SANS_B, 13), fill=NAVY)
    col_w = CW / 4
    rows = 9
    for i, (n, text, src, chip) in enumerate(TAIL):
        col, row = divmod(i, rows)
        tx = MX + col * col_w
        ty = y + 18 + row * 13
        label = f"{n} \u00b7 {text}"
        if chip:
            label += f" [{chip}]"
        label += f" \u00b7 {src}"
        t, ff = fit_one_line(d, label, SANS, 10, col_w - 8, 9)
        d.text((tx, ty), t, font=ff, fill=INK)

    # (10) red DATE CHECK box
    y = 968
    d.rectangle([MX, y, MX + CW, y + 34], fill=(253, 240, 235),
                outline=RED, width=2)
    lines, cf = fit_lines(d, DATE_CHECK, SANS, 11, CW - 16, 2, 10)
    ly = y + 4
    for ln in lines:
        d.text((MX + 8, ly), ln, font=cf, fill=(140, 10, 30))
        ly += 13

    # footer
    ft = ("Sources: AP \u00b7 Reuters \u00b7 BBC \u00b7 AFP \u00b7 Al Arabiya "
          "\u00b7 OHCHR \u00b7 Tokyo VAAC \u00b7 KVERT \u00b7 Chess.com \u00b7 "
          "FIDE \u00b7 Nature Physics \u00b7 NASA JPL \u00b7 WSJ \u00b7 "
          "Semafor \u00b7 Axios \u00b7 SCMP \u00b7 F1 \u00b7 BST Hyde Park "
          "\u00b7 WHO \u00b7 UN \u00b7 SEC filing.")
    t, f1 = fit_one_line(d, ft, SANS, 10, CW, 9)
    d.text((MX, 1005), t, font=f1, fill=GREY)
    ft2 = ("Scenes are original flat drawings, not photographs. Unverified "
           "claims are labelled CLAIM. Every story was reported or followed "
           "up on Friday 4 December 2026; chips mark the day of the event.")
    t, f2 = fit_one_line(d, ft2, SANS, 10, CW, 9)
    d.text((MX, 1014), t, font=f2, fill=GREY)

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
