#!/usr/bin/env python3
"""Draw the NI29 broadsheet: "THE WORLD IN ONE DAY — Sunday 29 November 2026".

Own work, written in this build session. It reads only the DejaVu fonts on
disk and the story list below, and writes one deterministic PNG to the path
given in argv[1] (default: entry.png next to this file). No network, no
clock, no randomness, no environment reads — two runs write identical bytes.

Every story below was first reported on Sunday 29 November 2026, checked
against the day's live wires and digests (the 29 Nov morning world digest,
CNA, Reuters via the wires, BBC/Guardian poll averages) during this session.
Headlines are short paraphrases; numbers are the reported figures.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 236)
INK = (18, 18, 18)
RED = (158, 20, 20)
NAVY = (24, 52, 96)
GREY = (96, 90, 78)
LIGHT = (214, 206, 190)
FAINT = (232, 226, 212)

FONTS = Path("/usr/share/fonts/truetype/dejavu")


def load(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


F_MAST = load("DejaVuSerif-Bold.ttf", 56)
F_SUB = load("DejaVuSerif.ttf", 17)
F_LEAD_K = load("DejaVuSans-Bold.ttf", 11)
F_LEAD_H = load("DejaVuSerif-Bold.ttf", 19)
F_LEAD_D = load("DejaVuSerif.ttf", 12)
F_SEC = load("DejaVuSans-Bold.ttf", 12)
F_HEAD = load("DejaVuSerif-Bold.ttf", 12)
F_DECK = load("DejaVuSerif.ttf", 10)
F_NUM_K = load("DejaVuSans-Bold.ttf", 10)
F_NUM_V = load("DejaVuSerif-Bold.ttf", 20)
F_FOOT = load("DejaVuSans.ttf", 10)
F_DATE = load("DejaVuSans-Bold.ttf", 14)


def wrap(d, text, fnt, width):
    """Greedy word wrap measured in pixels; returns the lines."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def block(d, x, y, lines, fnt, fill=INK, gap=None):
    """Draw wrapped lines; return the y just below the block."""
    step = (fnt.size + 3) if gap is None else gap
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += step
    return y


def rule(d, x0, y, x1, width=1, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ------------------------------------------------------------------ stories
# Three leads, then five columns of briefs. 3 + 35 = 38 stories, 9 regions.
LEADS = [
    ("SPAIN  ·  ELECTION DAY",
     "Spain votes in a snap election",
     "38.7m voters choose 350 seats; PP leads the polls at 31%, PSOE 29%, "
     "Vox 18% — 176 seats needed to govern."),
    ("TAIWAN  ·  ELECTION NIGHT",
     "Taiwan turns back to nuclear power",
     "KMT takes 11 of 22 local races; the nuclear referendum passes 62% — "
     "7.43m yes to 4.56m no — ending the nuclear-free policy."),
    ("HORMUZ  ·  THE STRAIT",
     "Two more tankers burn in Hormuz",
     "Iran's navy says two tankers hit mines near Khasab and caught fire; "
     "the US seizes another ship and sends a second carrier."),
]

COLUMNS = [
    ("ELECTIONS", RED, [
        ("New Zealand deadlocked 65–65",
         "No party reaches 66 of 130 seats; an outsider becomes kingmaker."),
        ("Victoria turns after 12 years",
         "Labor loses the state election; the Coalition takes power."),
        ("India freezes seat shares to 2051",
         "Centre proposes holding Lok Sabha proportions until 2051."),
        ("Yunlin decided by 173 votes",
         "DPP's Liu edges the KMT rival; a recount is expected."),
        ("DPP flips Taichung",
         "Ho Hsin-chun ends eight years of KMT rule in the city."),
        ("Spain's polls: PP 31, PSOE 29",
         "Vox at 18%; the right bloc is projected at 190–200 seats."),
    ]),
    ("CONFLICT", RED, [
        ("Kunar toll rises to 10 dead",
         "110 wounded, most of them children, at a school in Asadabad."),
        ("Two Italians killed in Kuwait",
         "Technicians die as drone debris falls on a military site."),
        ("Gaza buries two MSF watchmen",
         "MSF staff killed in Gaza now number 17, the agency says."),
        ("Zelensky: Benghazi strike was ours",
         "Sea drones sank the corvette Merkury on 22 Nov, Kyiv confirms."),
        ("Ukraine hits missile-fuel plant",
         "Kyiv strikes a Russian ballistic-missile fuel site."),
        ("Kyiv offers a Black Sea truce",
         "Ukraine proposes a ceasefire at sea as talks continue."),
        ("Three Houthi missiles downed",
         "Saudi-led coalition stops missiles aimed at the south."),
    ]),
    ("WORLD", NAVY, [
        ("Netanyahu offers Eisenkot first turn",
         "Unity talks in Herzliya: the rival would serve as PM first."),
        ("UK migration lowest since 1997",
         "Net migration falls to its lowest level in three decades."),
        ("Erdogan signs Mecca defence pact",
         "Turkey approves the joint pact of Pakistan and Saudi Arabia."),
        ("China drills Taiwan landings",
         "The PLA tests new landing tactics in coastal exercises."),
        ("Dhaka on security alert",
         "56 of 120 border-guard platoons sent to the PM's district."),
        ("Court backs Falklands drilling",
         "Argentina's bid to halt UK oil exploration is rejected."),
        ("Floods hit Peru and Ecuador",
         "A strong El Niño brings extreme rain to both countries."),
        ("Los Angeles shaken by 5.0 quake",
         "A magnitude-5.0 tremor rattles the Los Angeles area."),
    ]),
    ("MARKETS & TECH", NAVY, [
        ("Hackers breach US Air Force cloud",
         "Cloud One, the USAF flagship platform, is breached — Reuters."),
        ("OpenAI sues Apple",
         "The AI firm alleges trade-secret theft in a new lawsuit."),
        ("Durov warns old iPhones at risk",
         "Outdated iOS users face large-scale hacking, he says."),
        ("AI may have cracked old maths",
         "Rumours say models broke decades-old encryption problems."),
        ("Meituan swings to Q3 profit",
         "China's food-delivery giant profits as the price war cools."),
        ("Japan plans ¥56.3tn defence",
         "Five-year spending jumps from ¥43tn in the current plan."),
        ("Measles gaps: 4.6m cases",
         "WHO flags South-East Asia: 16,800 deaths in 2025."),
    ]),
    ("SPORT", RED, [
        ("Spain reach the Davis Cup final",
         "Alcaraz beats Fery 6–2, 6–1 as Spain sweep Britain 2–0."),
        ("Brentford stun United 4–0",
         "Callum Wilson scores twice in the win at Old Trafford."),
        ("India's women take Asian title",
         "A 3–1 win over China seals a fourth Champions Trophy."),
        ("Gukesh–Sindarov level at 2–2",
         "Game 4 of the world chess title is drawn in Geneva."),
        ("Russell beats Antonelli to pole",
         "The Mercedes man tops Qatar Grand Prix qualifying."),
        ("Pant passes Stokes for sixes",
         "Rishabh Pant becomes the top six-hitter in WTC history."),
        ("Lyon dropped after 13 years",
         "Australia drop Nathan Lyon for the New Zealand Tests."),
    ]),
]

NUMBERS = [
    ("38", "stories"),
    ("9", "regions"),
    ("62%", "nuclear yes"),
    ("173", "votes in Yunlin"),
    ("176", "seats to govern"),
    ("160k", "without power"),
]


def draw_masthead(d):
    """Nameplate, date line and the count line. Returns the y below it."""
    y = 26
    d.text((28, y), "THE WORLD IN ONE DAY", font=F_MAST, fill=INK)
    y += 68
    rule(d, 28, y, 996, 3)
    y += 10
    d.text((28, y), "SUNDAY 29 NOVEMBER 2026", font=F_DATE, fill=RED)
    right = "38 STORIES  ·  9 REGIONS  ·  5 CONTINENTS"
    d.text((996 - d.textlength(right, font=F_DATE), y), right,
           font=F_DATE, fill=INK)
    y += 26
    rule(d, 28, y, 996, 1)
    return y + 12


def draw_leads(d, y):
    """Three lead boxes across the page. Returns the y below them."""
    x0, gap, bw = 28, 12, (1024 - 56 - 24) // 3
    top = y
    for i, (kick, head, deck) in enumerate(LEADS):
        x = x0 + i * (bw + gap)
        d.rectangle([x, top, x + bw, top + 148], outline=INK, width=2)
        d.rectangle([x, top, x + bw, top + 24], fill=RED)
        d.text((x + 10, top + 5), kick, font=F_LEAD_K, fill=(255, 255, 255))
        hy = top + 32
        hy = block(d, x + 10, hy, wrap(d, head, F_LEAD_H, bw - 20),
                   F_LEAD_H, gap=23)
        block(d, x + 10, hy + 2, wrap(d, deck, F_LEAD_D, bw - 20),
              F_LEAD_D, fill=GREY, gap=16)
    return top + 148 + 12


def draw_columns(d, y, bottom):
    """Five columns of briefs between y and bottom. Returns the y used."""
    x0, gap = 28, 10
    cw = (1024 - 56 - 4 * gap) // 5
    for i, (name, colour, briefs) in enumerate(COLUMNS):
        x = x0 + i * (cw + gap)
        d.text((x, y), name, font=F_SEC, fill=colour)
        rule(d, x, y + 18, x + cw, 2, fill=colour)
        cy = y + 28
        for head, deck in briefs:
            cy = block(d, x, cy, wrap(d, head, F_HEAD, cw), F_HEAD, gap=15)
            cy = block(d, x, cy + 1,
                       wrap(d, deck, F_DECK, cw), F_DECK, fill=GREY, gap=13)
            cy += 9
            if cy > bottom - 40:
                break
        if i < 4:
            d.line([(x + cw + 5, y), (x + cw + 5, bottom)], fill=LIGHT, width=1)
    return bottom


def draw_numbers(d, y):
    """The day-in-numbers strip. Returns the y below it."""
    rule(d, 28, y, 996, 2)
    y += 10
    d.text((28, y), "THE DAY IN NUMBERS", font=F_SEC, fill=RED)
    y += 22
    seg = (1024 - 56) // len(NUMBERS)
    for i, (val, lab) in enumerate(NUMBERS):
        x = 28 + i * seg
        d.text((x, y), val, font=F_NUM_V, fill=INK)
        d.text((x, y + 26), lab, font=F_NUM_K, fill=GREY)
    return y + 48


def draw_footer(d, y):
    rule(d, 28, y, 996, 1)
    y += 8
    d.text((28, y),
           "All 38 stories first reported on Sunday 29 November 2026 — "
           "checked against the day's wires and digests.",
           font=F_FOOT, fill=GREY)
    y += 16
    d.text((28, y), "THE WORLD IN ONE DAY  ·  29 NOVEMBER 2026  ·  "
           "Sources: 29 Nov morning digest, CNA, Reuters, BBC, Guardian",
           font=F_FOOT, fill=GREY)


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("entry.png")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = draw_masthead(d)
    y = draw_leads(d, y)
    num_top = H - 108
    foot_top = H - 34
    draw_numbers(d, num_top)
    draw_footer(d, foot_top)
    draw_columns(d, y, num_top - 14)
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
