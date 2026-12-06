# v5 story data — Sunday 6 December 2026 (UTC).
# Every number here is used verbatim everywhere it appears on the page.
# Sources: ~/workspace/research_notes/dec-6-2026-world-news-20261206-0937/report.md
# plus Dec 6 roundups (Horizon, Vietnam News, Jist Feed, SimpleLife) and
# targeted searches on 6 Dec 2026 for the items below.
# Badge meanings: OFFICIAL = an authority's own word; CONFIRMED = two or more
# outlets; REPORTED = one outlet; CLAIM = one side, unverified.

LEADS = [
    dict(n=1, kicker="PAKISTAN \u00b7 WAR",
         headline="Mine attack kills 8 in Pakistan",
         body="Fighters stormed Barrick's Reko Diq copper-gold camp in "
              "Balochistan and took hostages. Eight died \u2014 one Australian, "
              "two South Africans, five Pakistanis.",
         why="A world-class mine shut; a blow to Pakistan's foreign investment.",
         src="Sun 6 Dec \u00b7 Al Jazeera \u00b7 Dawn \u00b7 CNN",
         badge="CONFIRMED", chip="8 KILLED", pic="mine"),
    dict(n=2, kicker="GAZA \u00b7 WAR",
         headline="Israel says Hamas chief killed in Gaza",
         body="Israel says an overnight strike in Gaza City killed Nafez "
              "Sabih, head of Hamas's military wing. Six were killed and "
              "eight wounded, Shifa Hospital said.",
         why="Hamas has not confirmed it; strikes go on despite the ceasefire.",
         src="Sun 6 Dec \u00b7 Reuters \u00b7 AP \u00b7 Al Jazeera",
         badge="CLAIM", chip="6 KILLED", pic="gaza"),
    dict(n=3, kicker="CHINA \u00b7 DISASTER",
         headline="Tunnel fire kills 26 in China",
         body="A truck tyre caught fire in the Jikeng Tunnel in Fujian, "
              "trapping 58 vehicles in thick smoke. All 26 who died were "
              "passengers on the bus behind the truck.",
         why="China's deadliest road-tunnel fire in years, officials say.",
         src="Sun 6 Dec \u00b7 AFP \u00b7 CGTN \u00b7 NHK",
         badge="CONFIRMED", chip="26 DEAD", pic="tunnel"),
]

SMALLS = [
    dict(n=4, kicker="UKRAINE \u00b7 WAR",
         headline="Russian strikes kill 12+ in Ukraine",
         body="Missiles hit Kyiv and Kaniv; the hydro dam was targeted, its road closed.",
         src="Reuters \u00b7 AP", badge="CONFIRMED", pic="dam"),
    dict(n=5, kicker="HORMUZ \u00b7 WAR",
         headline="F-16 down near Hormuz; pilot saved",
         body="Jet down 4 Dec; drone boat rescued the pilot. Cause under inquiry.",
         src="CNN \u00b7 Military Times", badge="REPORTED", pic="jet"),
    dict(n=6, kicker="MARKETS \u00b7 TECH",
         headline="Nvidia delays filing; Bitcoin sinks",
         body="Shares fell 7.8% to $138.81; Bitcoin below $42,000, lowest since Jan 2024.",
         src="Bloomberg \u00b7 BTCRepublic", badge="CONFIRMED", pic="chart_btc"),
    dict(n=7, kicker="INDONESIA \u00b7 UNREST",
         headline="At least 62 killed in Papua unrest",
         body="Police: 62+ dead, 11,000 displaced; worst toll in Wamena, 39 dead.",
         src="Reuters \u00b7 Nikkei", badge="REPORTED", pic="chart_papua"),
    dict(n=8, kicker="USA \u00b7 COURTS",
         headline="US executes Fort Hood gunman",
         body="Hasan, who killed 13 in 2009, shot by firing squad \u2014 first since 1961.",
         src="BBC", badge="OFFICIAL", pic="court"),
    dict(n=9, kicker="JAPAN \u00b7 MARKETS",
         headline="Bank of Japan to raise rate to 1.5%",
         body="BOJ told the government it plans a December rise, its third this year.",
         src="Kyodo \u00b7 Reuters", badge="REPORTED", pic="gauge"),
    dict(n=10, kicker="USA \u00b7 ECONOMY",
         headline="US jobs fall 6,000; Fed to raise rates",
         body="Payrolls fell 6,000 vs +86,000 expected; Fed still set to raise rates 9 Dec.",
         src="Morningstar", badge="CONFIRMED", pic="chart_jobs"),
    dict(n=11, kicker="GAMBIA \u00b7 VOTE",
         headline="Barrow leads Gambia count",
         body="110,759 to Darboe's 55,547, 21 of 53 seats. No winner declared yet.",
         src="3News \u00b7 IEC", badge="REPORTED", pic="ballot"),
    dict(n=12, kicker="SAUDI ARABIA \u00b7 WAR",
         headline="Houthi missile hits Saudi port",
         body="Missile hit Farasan port pier; no injuries, Saudi said. Two died in Yemen.",
         src="AP \u00b7 Deccan Herald", badge="REPORTED", pic="port"),
    dict(n=13, kicker="LEBANON \u00b7 UNREST",
         headline="Hezbollah protests hit day five",
         body="Beirut roads blocked; 80+ soldiers and security staff hurt since Tuesday.",
         src="Arab News \u00b7 AFP", badge="CONFIRMED", pic="street"),
]

# One-liners 14-37. Format: text + source in brackets, kept short on purpose.
ALSO = [
    (14, "Senegal migrant boat: >100 feared dead", "BBC"),
    (15, "Channel crossings: 3 dead in two days", "PA"),
    (16, "Two Britons freed after 18 years in Dubai jail", "BBC"),
    (17, "MI6 chief: >600,000 Russian troops killed", "AP"),
    (18, "Zaporizhzhia nuclear plant back on the grid", "IAEA"),
    (19, "Israel seeks urgent UN council meeting on Syria", "UN"),
    (20, "Iran: 5 tankers on fire in Hormuz; US denies", "IRGC"),
    (21, "US admiral warns over China space-weapon test", "Reuters"),
    (22, "TSMC breaks ground on 5th Arizona fab", "TSMC"),
    (23, "US stocks go 23 hours a day from tonight", "WSJ"),
    (24, "Saudi coalition downs missile bound for Riyadh", "AP"),
    (25, "US launches audit of H-1B visa programme", "Labor Dept"),
    (26, "Eisenkot faces midnight deadline to form govt", "Haaretz"),
    (27, "Euro 2028 draw: 54 nations learn groups tonight", "AP"),
    (28, "Hadjar takes first F1 pole in Abu Dhabi", "Reuters"),
    (29, "Sixers win WBBL final by 1 wicket, 1 ball left", "BBC"),
    (30, "Niemann wins Australian Open in play-off", "BBC"),
    (31, "Australia heat tops 40\u00b0C; bushfire warnings", "BOM"),
    (32, "Ecuador floods: 1 dead, 3 missing", "Ecuador govt"),
    (33, "France halves tourist visas for Russians", "Paris"),
    (34, "Rain floods tent camps in Gaza", "Gaza media"),
    (35, "India's mehndi joins UNESCO heritage list", "UNESCO"),
    (36, "US agent critically injures man in Texas", "AP"),
    (37, "NASA's Europa Clipper buzzes Earth", "NASA"),
]

NUMBERS = [
    ("26", "DEAD IN TUNNEL FIRE", "3"),
    ("62", "KILLED IN PAPUA", "7"),
    ("8", "KILLED AT REKO DIQ", "1"),
    ("12", "KILLED IN UKRAINE", "4"),
    ("$42,000", "BITCOIN BELOW", "6"),
    ("\u22126,000", "US JOBS IN NOV", "10"),
]

TIMELINE = [
    ("03:00", "Gaza strike hits al-Quds tower"),
    ("07:31", "Channel deaths reported"),
    ("08:27", "Gambia count: 21 of 53 seats"),
    ("08:52", "Shifa toll: 6 killed, 8 wounded"),
    ("17:00", "Euro 2028 draw, Belfast"),
    ("21:59", "Eisenkot deadline, Jerusalem"),
]

DATE_CHECK = (
    "All 37 stories happened or were first reported on Sun 6 Dec 2026 "
    "(UTC). Left out as other days' news: Australia's under-16 ban "
    "\u2014 in force 10 Dec 2025 \u00b7 India's delimitation bill "
    "\u2014 passed 3 Dec \u00b7 Haiti's 1.5m displaced \u2014 reported "
    "1 Dec \u00b7 Ebola vaccine doses \u2014 given 30 Nov \u00b7 Buffett's "
    "death \u2014 Wed 2 Dec \u00b7 Dinosaur Tromerosaurus \u2014 news "
    "3\u20134 Dec. Undecided: Gambia's winner \u00b7 Eisenkot's govt. "
    "Hedged: F-16 cause \u00b7 Hormuz tanker fires (Iran's claim; "
    "US denies)."
)

LEGEND = [
    ("OFFICIAL", "an authority's own word"),
    ("CONFIRMED", "two or more outlets"),
    ("REPORTED", "one outlet"),
    ("CLAIM", "one side, unverified"),
]

# Map pins for the 13 pictured stories: (lon, lat, dx, dy) display offset in px.
PINS = {
    1: (61.9, 29.5, 0, 0),      # Reko Diq, Pakistan
    2: (34.45, 31.5, -14, -10), # Gaza City
    3: (119.0, 26.5, 0, 0),     # Fujian, China
    4: (31.5, 49.5, 0, 0),      # Kaniv/Kyiv, Ukraine
    5: (56.5, 26.5, 10, 8),     # Strait of Hormuz
    6: (-122.0, 37.0, 0, 0),    # Santa Clara, USA
    7: (138.0, -4.0, 0, 0),     # Papua, Indonesia
    8: (-97.8, 31.0, 0, 0),     # Fort Hood, Texas
    9: (139.7, 35.7, 0, 0),     # Tokyo, Japan
    10: (-77.0, 38.9, 0, 0),    # Washington DC, USA
    11: (-16.6, 13.45, 0, 0),   # Banjul, Gambia
    12: (42.1, 16.7, 0, 12),    # Farasan, Saudi Arabia
    13: (35.5, 33.9, 12, -12),  # Beirut, Lebanon
}
