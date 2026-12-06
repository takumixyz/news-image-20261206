# v7 story data — Sunday 6 December 2026 (UTC).
# Rebuild from scratch after the v6 fact audit: ONLY stories verified as
# 6 Dec news are on the page. 31 stories, 15 pictured (3 leads + 12 small).
# The other 31 v6 stories were CUT (date-wrong) and appear only in the
# DATE CHECK box as excluded stories, correctly dated.
# Sources with URL + timestamp for every story:
# ~/workspace/research_notes/news-image-v7-20261206/stories.md
# Region convention: region = place of the event. Bitcoin (global market,
# no location) = GLOBAL. MH370 = E. Asia (flight origin Malaysia).
# Counts: MIDDLE EAST 6 · EUROPE 4 · E. ASIA 6 · AFRICA 1 · OCEANIA 4 ·
# N. AMERICA 8 · S. ASIA 1 · GLOBAL 1 = 31.
# Badge meanings: OFFICIAL = an authority's own word; CONFIRMED = two or more
# outlets; REPORTED = one outlet; CLAIM = one side, unverified.
# Every number here is used verbatim everywhere it appears.

LEADS = [
    dict(n=1, kicker="GAZA \u00b7 WAR",
         headline="Israel says Hamas chief killed in Gaza",
         body="Israel says an overnight strike in Gaza City killed Nafez "
              "Sabih, head of Hamas's military wing. 6 killed, 8 wounded, "
              "Shifa Hospital said.",
         why="Hamas has not confirmed it; strikes go on despite the ceasefire.",
         src="Sun 6 Dec \u00b7 Reuters \u00b7 AP \u00b7 Al Jazeera",
         badge="CLAIM", chip="6 KILLED", pic="gaza"),
    dict(n=2, kicker="UKRAINE \u00b7 WAR",
         headline="Russia fires 127 drones; Ukraine downs 117",
         body="Russia attacked overnight with 127 drones, 54 of them jet "
              "Shaheds. Air defences downed or jammed 117 by 07:30; hits "
              "at 6 sites.",
         why="Jet Shaheds are Russia's newest drone threat; the attack was "
              "still going at dawn.",
         src="Sun 6 Dec \u00b7 Ukraine Air Force \u00b7 Ukrainska Pravda",
         badge="REPORTED", chip="117 DOWNED", pic="drones"),
    dict(n=3, kicker="ASIA \u00b7 AVIATION",
         headline="Search for MH370 resumes",
         body="Families say the search for MH370 resumes on Sunday, 12 years "
              "after the jet vanished with 239 aboard. Ocean Infinity covers "
              "15,000 sq km.",
         why="No trace of the 239 aboard has ever been found; $70m only if "
              "wreckage is found.",
         src="Sun 6 Dec \u00b7 Reuters",
         badge="CLAIM", chip="239 ABOARD", pic="search"),
]

SMALLS = [
    dict(n=4, kicker="JAPAN \u00b7 MARKETS",
         headline="Bank of Japan to raise rate to 1.5%",
         body="BOJ plans a December rise to 1.5%, its third this year.",
         src="Kyodo \u00b7 Reuters", badge="REPORTED", pic="gauge",
         chip="1.5%"),
    dict(n=5, kicker="GAMBIA \u00b7 VOTE",
         headline="Barrow closes in on Gambia win",
         body="164,694 (49.9%) to Darboe's 92,204. No winner yet.",
         src="IEC \u00b7 Alkamba Times", badge="REPORTED", pic="ballot",
         chip="49.9%"),
    dict(n=6, kicker="AUSTRALIA \u00b7 CLIMATE",
         headline="South Australia hits 46\u00b0C",
         body="Heat hit 46\u00b0C in South Australia; extreme fire danger.",
         src="Guardian \u00b7 Weatherzone", badge="CONFIRMED", pic="thermo46",
         chip="46\u00b0C"),
    dict(n=7, kicker="MARKETS \u00b7 CRYPTO",
         headline="Bitcoin at $43,728, down 26% in a week",
         body="Bitcoin at $43,728 on Sunday, down 26.6% in a week.",
         src="FinanceFeeds \u00b7 CoinGecko", badge="REPORTED", pic="btc",
         chip="\u221226.6%"),
    dict(n=8, kicker="INDONESIA \u00b7 DISASTER",
         headline="M5.6 quake strikes East Java",
         body="Deep M5.6 quake 108 km off Bangkalan; no tsunami threat.",
         src="USGS", badge="OFFICIAL", pic="quake",
         chip="M5.6"),
    dict(n=9, kicker="UAE \u00b7 MOTORSPORT",
         headline="Dunne is Ireland's first F2 champion",
         body="Dunne took the F2 title after Tsolov retired on lap 1.",
         src="Reuters", badge="CONFIRMED", pic="race",
         chip="F2 CHAMPION"),
    dict(n=10, kicker="SAUDI ARABIA \u00b7 SPORT",
         headline="Kopylov stuns Adesanya in Riyadh",
         body="Kopylov beat ex-champion Adesanya on points in Riyadh.",
         src="Al Jazeera", badge="CONFIRMED", pic="ufc",
         chip="49\u201346"),
    dict(n=11, kicker="CANADA \u00b7 SPORT",
         headline="Ovechkin's 931st ends 21-game drought",
         body="931st goal in his 1,600th game; Caps routed Calgary 10\u20133.",
         src="AP", badge="CONFIRMED", pic="hockey",
         chip="931ST GOAL"),
    dict(n=12, kicker="EUROPE \u00b7 SPORT",
         headline="Euro 2028 draw tonight: 54 nations",
         body="Draw in Belfast: 54 nations in 12 groups; 8 seeds wait.",
         src="AP", badge="REPORTED", pic="ball",
         chip="54 NATIONS"),
    dict(n=13, kicker="AUSTRALIA \u00b7 SPORT",
         headline="Niemann wins Australian Open",
         body="Beat Hisatsune in a play-off; Hisatsune shot 63.",
         src="Reuters", badge="CONFIRMED", pic="golf",
         chip="PLAY-OFF WIN"),
    dict(n=14, kicker="AUSTRALIA \u00b7 DISASTER",
         headline="Shark attack kills surfer, 22, in NSW",
         body="Phillip Davies, 22, killed at Handkerchief Beach, Narooma.",
         src="NSW Police \u00b7 Surfer", badge="CONFIRMED", pic="shark",
         chip="SURFER, 22"),
    dict(n=15, kicker="USA \u00b7 MARKETS",
         headline="US stocks go 23 hours a day from tonight",
         body="NYSE, Nasdaq open overnight, 9pm\u20134am ET.",
         src="WSJ", badge="REPORTED", pic="clock",
         chip="23/5"),
]

# One-liners 16-31. Format: text + source in brackets, kept short on purpose.
ALSO = [
    (16, "Saudi coalition destroys 4 Houthi drones on Sunday", "Arab News"),
    (17, "Market collapse in Malang kills at least 3", "AP"),
    (18, "Eisenkot faces midnight deadline to form govt", "Haaretz"),
    (19, "Lebanon's Aoun urges calm after Hezbollah protests", "Reuters"),
    (20, "Le Pen, Meloni set for Rome talks", "Reuters"),
    (21, "Ukrainian drones strike plant in Russia's Tver region", "Reuters"),
    (22, "Bus crash in India kills 3, injures 7", "The Hindu"),
    (23, "Agenus cancer data presented at ESMO Asia", "Business Wire"),
    (24, "NeurIPS opens in Sydney; ~8,000 papers", "Nature"),
    (25, "Georgia 34\u201317 Texas; third straight SEC title", "AP"),
    (26, "Indiana 31\u201321 UCLA; Big Ten title", "AP"),
    (27, "Celtics 117\u2013103 Pistons; NBA Cup semis", "AP"),
    (28, "Grizzlies 102\u201388 Blazers; NBA Cup semis", "AP"),
    (29, "UTSA 39\u201338 N. Texas in OT; American title", "AP"),
    (30, "Michigan women 105\u201370 Oklahoma", "AP"),
    (31, "S. Korea nominee apologises for 2011 remarks", "AFP"),
]

NUMBERS = [
    ("6", "KILLED IN GAZA", "1"),
    ("117", "DRONES DOWNED", "2"),
    ("164,694", "BARROW VOTES", "5"),
    ("46\u00b0C", "SA HEAT", "6"),
    ("$43,728", "BITCOIN SUNDAY", "7"),
    ("931", "OVECHKIN GOALS", "11"),
]

TIMELINE = [
    ("02:55", "Agenus data at ESMO Asia"),
    ("06:03", "M5.6 quake, East Java"),
    ("06:50", "BOJ plans 1.5% rise"),
    ("10:00", "Gambia count: Barrow 49.9%"),
    ("17:00", "Euro 2028 draw, Belfast"),
    ("21:59", "Eisenkot deadline, Jerusalem"),
]

DATE_CHECK = (
    "All 31 stories happened or were first reported on Sun 6 Dec 2026 "
    "(UTC). Left out as other days' news: Reko Diq attack \u2014 5 Dec \u00b7 "
    "Jikeng tunnel fire \u2014 4/5 Dec \u00b7 F-16 down \u2014 4 Dec \u00b7 "
    "Papua toll \u2014 4 Dec \u00b7 Nvidia/Bitcoin \u2014 4 Dec \u00b7 US jobs "
    "\u2014 4 Dec \u00b7 Fort Hood execution \u2014 5 Dec \u00b7 Buffett died "
    "Tue 1 Dec \u00b7 Australia under-16 ban \u2014 10 Dec 2025 \u00b7 India "
    "bill \u2014 3 Dec \u00b7 Haiti 1.5m \u2014 1 Dec \u00b7 Ebola doses \u2014 "
    "30 Nov. Undecided: Gambia winner \u00b7 Eisenkot govt. Hedged: F-16 "
    "cause \u00b7 tanker fires (Iran's claim)."
)

LEGEND = [
    ("OFFICIAL", "an authority's own word"),
    ("CONFIRMED", "two or more outlets"),
    ("REPORTED", "one outlet"),
    ("CLAIM", "one side, unverified"),
]

# Map pins for the 15 pictured stories: (lon, lat, dx, dy) display offset in px.
PINS = {
    1: (34.45, 31.5, -14, -10),  # Gaza City
    2: (30.5, 50.4, 0, 0),       # Kyiv, Ukraine
    3: (101.7, 3.1, 0, 0),       # Kuala Lumpur (MH370 origin)
    4: (139.7, 35.7, 0, 0),      # Tokyo, Japan
    5: (-16.6, 13.45, 0, 0),     # Banjul, Gambia
    6: (138.6, -34.9, 0, 0),     # Adelaide, South Australia
    7: (-74.0, 40.7, -16, -12),  # New York (Bitcoin / global markets)
    8: (112.7, -7.0, 0, 0),      # Bangkalan, East Java
    9: (54.4, 24.5, 0, 0),       # Abu Dhabi, UAE
    10: (46.7, 24.7, 0, 0),      # Riyadh, Saudi Arabia
    11: (-114.1, 51.0, 0, 0),    # Calgary, Canada
    12: (-5.9, 54.6, 0, 0),      # Belfast
    13: (145.0, -38.0, 0, 0),    # Melbourne (Kingston Heath)
    14: (150.1, -36.2, 0, 0),    # Narooma, NSW
    15: (-74.0, 40.7, 14, 10),   # New York (NYSE 23/5 trading)
}
