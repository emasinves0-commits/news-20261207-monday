#!/usr/bin/env python3
"""gen_monday.py — Monday 7 December 2026 front page (1024x1024).

Next edition of our news-image series. Post-mortem fix vs the Sunday
edition (final 1085/5236): the lead is chosen by board consensus —
Eisenkot's government vote is the story rival Monday pages lead with —
and every main card is a Monday development or a Sunday result
reported on Monday with its true timing stated in the body. Earlier
stories sit only in the labelled background strip with true dates.
Deterministic; reuses genlib helpers.
"""
import hashlib
import math
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import genlib
from genlib import (F_CONDB, F_CONDEB, F_COND, F_REG, F_SERIF, F_SERIF_BOLD,
                    F_SERIF_BLACK, GREY, INK, LAND, LAND_EDGE, LINE, NAVY,
                    PAPER, PAPER2, RED, SEA, SKY, fit_text, font, warn)

W, H = 1024, 1024
MX = 24
CW = W - 2 * MX
GOLD = (250, 220, 120)
TEAL = (13, 95, 100)
NIGHT = (24, 30, 58)
GREEN = (28, 110, 70)
DATE = "7 DEC 2026"

LEAD = {"art": "knesset", "kicker": "ISRAEL · GOVERNMENT VOTE",
        "head": "Eisenkot presents his government: Netanyahu's era faces its vote",
        "body": ("Gadi Eisenkot has told President Herzog his government "
                 "is formed, starting a seven-day clock to a confidence "
                 "vote. His bloc holds 47 seats: with Ra'am's eight and "
                 "the Joint List abstaining, he wins 55–54."),
        "why": "It can end the longest premiership in Israel's history.",
        "stat": "47 OF 61 NEEDED", "source": "AP · REUTERS · TIMES OF ISRAEL",
        "cap": "The Knesset chamber: 120 seats, 61 for a majority. Eisenkot's bloc holds 47."}

LEADS = [
    {"n": 2, "art": "marbles", "kicker": "THE GAMBIA · RESULT DECLARED",
     "head": "Barrow wins a third term as the marbles are declared",
     "body": ("Final count: Barrow 309,674 (39.31%) beats Darboe "
              "271,822 (34.50%); Bensouda third on 13.26%."),
     "why": "Earth's only marble ballot keeps Barrow in power on under 40%.",
     "stat": "39.31% · THIRD TERM", "source": "IEC · AP · ALKAMBA TIMES"},
    {"n": 3, "art": "mine", "kicker": "PAKISTAN · REKO DIQ",
     "head": "Pakistan hunts facilitators as Barrick halts Reko Diq",
     "body": ("Monday search after the 2,000 kg car bomb: 19 of 23 "
              "hostages freed, four killed; Barrick halts work."),
     "why": "One weekend attack stops a giant copper-gold project cold.",
     "stat": "2,000 KG BOMB", "source": "DAWN · CNN · BARRICK"},
    {"n": 4, "art": "f1car", "kicker": "UAE · FORMULA 1 FINALE",
     "head": "Verstappen steals the finale on lap 57; Antonelli champion",
     "body": ("Sunday: Verstappen passed Piastri to win. Monday: "
              "stewards rule on Norris; McLaren P3 by one point."),
     "why": "The season ends on a penultimate-lap pass and a one-point verdict.",
     "stat": "1 POINT · McLAREN P3", "source": "SKY SPORTS · AP · FORMULA 1"},
]

GRID = [
    {"n": 5, "art": "chess", "kicker": "SWITZERLAND · CHESS",
     "head": "Game 11: Sindarov White, Gukesh running out of road",
     "body": "Game 10 drawn Sunday: Sindarov leads 6–4; first to 7½ wins.",
     "stat": "6–4", "source": "FIDE · CHESS.COM"},
    {"n": 6, "art": "cyprus", "kicker": "N. CYPRUS · ELECTION",
     "head": "CTP leads as Turkish Cypriot count completes",
     "body": "50 seats, 227,642 voters: centre-left CTP ahead of Üstel's UBP.",
     "stat": "50 SEATS", "source": "CNA · ANADOLU"},
    {"n": 7, "art": "nzcount", "kicker": "NEW ZEALAND · RECOUNT",
     "head": "189 votes keep Luxon one seat short",
     "body": "Labour wins Hamilton East recount 16,223–16,034; bloc still short.",
     "stat": "16,223–16,034", "source": "REUTERS"},
    {"n": 8, "art": "scamraid", "kicker": "SRI LANKA · SCAM RAID",
     "head": "120 scam suspects held until Dec 16",
     "body": "Colombo raid on Chinese intelligence: 79 Vietnamese, 39 Chinese, 2 Cambodians.",
     "stat": "120 HELD", "source": "AFP"},
    {"n": 9, "art": "bondi", "kicker": "AUSTRALIA · BONDI",
     "head": "15,000 remember at Bondi; accused faces court",
     "body": "We Are One memorial Sunday night; man charged, refused bail, in court Monday.",
     "stat": "15,000 GATHER", "source": "ABC · BBC · NSW POLICE"},
    {"n": 10, "art": "berlin", "kicker": "GERMANY · FINANCE",
     "head": "Five finance ministers meet in Berlin",
     "body": "Klingbeil hosts Estonia, France, Luxembourg, Portugal at 13:30 GMT.",
     "stat": "13:30 GMT", "source": "REUTERS"},
    {"n": 11, "art": "trophy", "kicker": "US · COLLEGE FOOTBALL",
     "head": "Playoff field set: Georgia takes the top seed",
     "body": "Georgia, Utah, Notre Dame, Wake Forest earn byes; Boise State No. 12.",
     "stat": "12 TEAMS", "source": "ESPN · NCAA"},
    {"n": 12, "art": "snooker", "kicker": "ENGLAND · SNOOKER",
     "head": "Trump–Wu final decided in York",
     "body": "50th UK final: Trump led 5–2 after the afternoon session Sunday.",
     "stat": "£312,500", "source": "WST · TNT SPORTS"},
    {"n": 13, "art": "beach", "kicker": "SENEGAL · BEACH SOCCER",
     "head": "Senegal–Morocco crown decided in Saly",
     "body": "Hosts Senegal met Morocco in Sunday's final; both at 2027 World Cup.",
     "stat": "FINAL · SALY", "source": "CAF"},
]

BRIEFS = [
    ("US", "H-1B/PERM fraud audit opens nationwide", "DOL OIG"),
    ("US", "Pearl Harbor at 85: Hawaii marks Dec 7, 1941", "AP"),
    ("JAPAN", "Heavy rain Dec 6–8, Sea of Japan side", "JMA · KYODO"),
    ("GLOBAL", "Bitcoin $46,567; weekend low $40,797", "FINNHUB"),
    ("QATAR", "MI6 chief warns of AI peril at Doha Forum", "REUTERS"),
    ("CHINA", "Admiral: orbital weapon test 'removes veil'", "REUTERS"),
]

BACKGROUND = [
    ("6 DEC", "Israeli strike kills Hamas military chief Nafiz Sobaih in Gaza City", "AP · REUTERS"),
    ("6 DEC", "Coalition downs Houthi drones over Riyadh; Sanaa depot struck", "COALITION"),
    ("1 DEC", "Warren Buffett, 'Oracle of Omaha', dies at 96", "REUTERS"),
    ("4 DEC", "Gaza force: up to 500 troops within 60 days, base at Rafah", "AP"),
    ("5 DEC", "Fort Hood shooter Nidal Hasan executed by firing squad", "REUTERS"),
    ("5 DEC", "Fujian tunnel truck fire kills 26, toll confirmed Saturday", "XINHUA"),
]

NUMBERS = [("47", "Eisenkot seats of 61 needed"),
           ("39.31%", "Barrow's winning Gambia share"),
           ("2,000 kg", "car bomb at Reko Diq camp"),
           ("1 pt", "McLaren's constructors' margin"),
           ("189", "votes in Hamilton East recount"),
           ("120", "scam suspects held in Colombo")]

TIMELINE = ("13:30 Berlin finance ministers  ·  14:00 Chess Game 11  ·  "
            "Knesset vote window  ·  Bondi court  ·  Gambia reactions")

PINS = [(35.2, 31.8, 1), (-15.0, 13.5, 2), (66.5, 29.5, 3), (58.0, 20.0, 4),
        (8.0, 46.8, 5), (33.0, 35.2, 6), (172.0, -41.0, 7), (80.7, 7.9, 8),
        (151.0, -33.8, 9), (13.4, 52.5, 10), (-98.0, 39.0, 11),
        (-1.0, 54.0, 12), (-17.0, 14.4, 13)]
INDEX = ["Israel vote", "Gambia result", "Reko Diq hunt", "F1 finale",
         "Chess Game 11", "Cyprus count", "NZ recount", "Scam raid",
         "Bondi memorial", "Berlin finance", "Playoff field",
         "UK snooker", "Beach soccer"]
NUM_REFS = [1, 2, 3, 4, 7, 8]


def _frame(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)


def scene_knesset(d, x, y, w, h):
    """Knesset chamber: seat arc, 47 of 61 lit, vote gavel."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 236, 244))
    base = y + h - 26
    cx = x + w / 2
    # seat arc: 61 dots in 4 arcs, first 47 lit navy
    idx = 0
    for row in range(4):
        r = 34 + row * 17
        n = 10 + row * 3
        for k in range(n):
            a = math.pi * (0.08 + 0.84 * k / max(n - 1, 1))
            px = cx + math.cos(a) * r * 1.55
            py = base - 6 - math.sin(a) * r * 0.62
            col = NAVY if idx < 47 else (200, 200, 200)
            d.ellipse([px - 3.5, py - 3.5, px + 3.5, py + 3.5], fill=col)
            idx += 1
    # speaker table + gavel
    d.rectangle([cx - 34, base - 4, cx + 34, base + 8], fill=(120, 90, 55))
    d.line([(cx + 14, base - 16), (cx + 26, base - 5)], fill=(90, 65, 40), width=3)
    d.rectangle([cx + 22, base - 19, cx + 33, base - 12], fill=(90, 65, 40))
    # seat bar: 47 filled of 61
    bx0, bx1 = x + 12, x + w - 12
    by = y + h - 20
    d.rectangle([bx0, by, bx1, by + 9], fill=(205, 208, 215), outline=INK)
    d.rectangle([bx0, by, bx0 + (bx1 - bx0) * 47 / 61, by + 9], fill=NAVY)
    f = font(F_CONDEB, 12)
    d.text((x + 10, y + 8), "120 SEATS · 61 TO GOVERN", font=f, fill=NAVY)
    f = font(F_CONDEB, 13)
    d.text((x + 10, y + h - 36), "47 LIT · 14 SHORT", font=f, fill=RED)
    _frame(d, x, y, w, h)


def scene_marbles(d, x, y, w, h):
    """Declared result: three candidate drums, marble boards, queue."""
    d.rectangle([x, y, x + w, y + h], fill=(245, 232, 200))
    d.ellipse([x + w - 58, y + 8, x + w - 26, y + 38], fill=(250, 205, 80))
    base = y + h - 24
    d.rectangle([x, base, x + w, y + h], fill=(196, 160, 105))
    cols = [(200, 60, 50), (40, 110, 180), (40, 150, 80)]
    for i, col in enumerate(cols):
        dx = x + 26 + i * (w - 70) / 2.6
        dw = (w - 70) / 3.4
        d.rectangle([dx, base - 62, dx + dw, base], fill=col)
        d.rectangle([dx, base - 62, dx + dw, base - 52], fill=(70, 60, 50))
        d.ellipse([dx + dw / 2 - 9, base - 48, dx + dw / 2 + 9, base - 30],
                  fill=(250, 245, 230))
        d.ellipse([dx + dw / 2 - 4, base - 44, dx + dw / 2 + 4, base - 36],
                  fill=(120, 100, 80))
        for r in range(3):
            for c in range(4):
                mx = dx + 8 + c * (dw - 16) / 3
                my = base - 22 + r * 7
                d.ellipse([mx - 2.5, my - 2.5, mx + 2.5, my + 2.5],
                          fill=(250, 245, 230))
    d.ellipse([x + w / 2 - 4, base - 84, x + w / 2 + 4, base - 76], fill=RED)
    d.line([(x + w / 2, base - 92), (x + w / 2, base - 86)], fill=RED, width=2)
    bx = x + w - 92
    d.rectangle([bx, y + 34, bx + 74, y + 84], fill=(150, 110, 70))
    for r in range(4):
        for c in range(6):
            hx = bx + 8 + c * 11
            hy = y + 42 + r * 10
            d.ellipse([hx, hy, hx + 6, hy + 6], fill=(90, 65, 40))
    f = font(F_CONDEB, 10)
    d.text((x + 10, y + 8), "MARBLES DECLARED", font=f, fill=(120, 70, 30))
    _frame(d, x, y, w, h)


def scene_mine(d, x, y, w, h):
    """Reko Diq: desert camp, headframe, rescue vehicles at dawn."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 214, 160))
    d.ellipse([x + 14, y + 8, x + 40, y + 32], fill=(250, 170, 60))
    base = y + h - 16
    d.polygon([(x, base), (x + w * 0.4, y + 26), (x + w * 0.75, base)],
              fill=(205, 160, 105))
    d.polygon([(x + w * 0.5, base), (x + w * 0.82, y + 20), (x + w, base)],
              fill=(185, 140, 90))
    d.rectangle([x, base, x + w, y + h], fill=(170, 125, 80))
    hx = x + w * 0.42
    d.line([(hx - 16, base), (hx, base - 44)], fill=(60, 55, 50), width=3)
    d.line([(hx + 16, base), (hx, base - 44)], fill=(60, 55, 50), width=3)
    d.line([(hx - 10, base - 20), (hx + 10, base - 20)], fill=(60, 55, 50), width=2)
    for vx in (0.14, 0.66):
        vx0 = x + w * vx
        d.rectangle([vx0, base - 12, vx0 + 34, base - 2], fill=(240, 240, 235))
        d.rectangle([vx0 + 22, base - 18, vx0 + 34, base - 12], fill=(240, 240, 235))
        d.ellipse([vx0 + 4, base - 5, vx0 + 11, base + 2], fill=(40, 40, 45))
        d.ellipse([vx0 + 24, base - 5, vx0 + 31, base + 2], fill=(40, 40, 45))
        d.rectangle([vx0 + 10, base - 10, vx0 + 14, base - 4], fill=RED)
        d.rectangle([vx0 + 8, base - 8, vx0 + 16, base - 6], fill=RED)
    _frame(d, x, y, w, h)


def scene_f1car(d, x, y, w, h):
    """Yas Marina at dusk: Verstappen's lap-57 pass under floodlights."""
    d.rectangle([x, y, x + w, y + h], fill=(38, 44, 84))
    d.ellipse([x + w - 44, y + 8, x + w - 22, y + 28], fill=(245, 240, 220))
    for lx in (0.12, 0.5, 0.85):
        px = x + w * lx
        d.line([(px, y + 16), (px, y + h - 22)], fill=(160, 170, 200), width=2)
        d.ellipse([px - 5, y + 8, px + 5, y + 18], fill=(250, 235, 170))
    base = y + h - 14
    d.rectangle([x, base, x + w, y + h], fill=(60, 64, 80))
    d.line([(x, base + 2), (x + w, base + 2)], fill=(240, 240, 235), width=2)
    cy = base - 12
    d.polygon([(x + 18, cy), (x + w * 0.42, cy - 12), (x + w * 0.62, cy - 10),
               (x + w - 26, cy - 3), (x + w - 20, cy + 3), (x + 26, cy + 4)],
              fill=(200, 40, 40))
    d.rectangle([x + w * 0.44, cy - 20, x + w * 0.58, cy - 11], fill=(30, 30, 40))
    d.rectangle([x + 14, cy - 14, x + 22, cy + 2], fill=(30, 30, 40))
    for wx in (0.3, 0.78):
        px = x + w * wx
        d.ellipse([px - 9, cy - 4, px + 9, cy + 12], fill=(20, 20, 26))
        d.ellipse([px - 4, cy + 1, px + 4, cy + 8], fill=(180, 185, 195))
    f = font(F_CONDEB, 11)
    d.text((x + 48, y + 6), "LAP 57 · VERSTAPPEN", font=f, fill=GOLD)
    _frame(d, x, y, w, h)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 230, 212))
    s = min(w, h - 16) * 0.11
    ox, oy = x + (w - 8 * s) / 2, y + 16 + (h - 16 - 8 * s) / 2
    for r in range(8):
        for c in range(8):
            col = (240, 230, 205) if (r + c) % 2 == 0 else (140, 105, 70)
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                         oy + (r + 1) * s], fill=col)
    for (c, r, col) in ((2, 5, (250, 248, 240)), (5, 2, (40, 40, 48)),
                        (4, 4, (250, 248, 240)), (3, 3, (40, 40, 48))):
        px, py = ox + (c + 0.5) * s, oy + (r + 0.5) * s
        d.ellipse([px - s * 0.3, py - s * 0.42, px + s * 0.3, py - s * 0.05],
                  fill=col, outline=INK)
        d.rectangle([px - s * 0.34, py - s * 0.08, px + s * 0.34, py + s * 0.3],
                    fill=col, outline=INK)
    f = font(F_CONDEB, 10)
    d.text((x + 6, y + 4), "GAME 11", font=f, fill=INK)
    _frame(d, x, y, w, h)


def scene_cyprus(d, x, y, w, h):
    """Cyprus island silhouette with ballot boxes, count completing."""
    d.rectangle([x, y, x + w, y + h], fill=(205, 228, 242))
    cx, cy = x + w * 0.42, y + h * 0.46
    pts = [(cx - 30, cy + 6), (cx - 18, cy - 12), (cx + 4, cy - 16),
           (cx + 26, cy - 8), (cx + 34, cy + 2), (cx + 16, cy + 10),
           (cx - 6, cy + 14), (cx - 22, cy + 12)]
    d.polygon(pts, fill=(214, 190, 130), outline=(140, 115, 70))
    d.line([(cx - 26, cy - 2), (cx + 30, cy - 4)], fill=RED, width=2)
    for i, bxr in enumerate((0.68, 0.84)):
        bx = x + w * bxr
        by = y + h - 26
        d.rectangle([bx, by, bx + 20, by + 16], fill=(240, 240, 235), outline=INK)
        d.line([(bx + 4, by + 3), (bx + 16, by + 3)], fill=INK, width=2)
        d.polygon([(bx + 7, by - 8), (bx + 13, by - 8), (bx + 11, by - 1),
                   (bx + 9, by - 1)], fill=(245, 245, 240), outline=INK)
    f = font(F_CONDEB, 9)
    d.text((x + 5, y + 3), "50 SEATS", font=f, fill=NAVY)
    _frame(d, x, y, w, h)


def scene_nzcount(d, x, y, w, h):
    """Recount table: two stacks of ballots, 189-vote gap."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 240, 232))
    base = y + h - 14
    d.rectangle([x, base, x + w, y + h], fill=(150, 140, 120))
    for i, (bxr, hh, col) in enumerate(((0.22, 30, (200, 60, 50)),
                                        (0.58, 26, (40, 110, 180)))):
        bx = x + w * bxr
        for k in range(5):
            d.rectangle([bx + k * 1.5, base - hh + k * 4, bx + 26 + k * 1.5,
                         base - hh + 6 + k * 4], fill=(250, 248, 240), outline=LINE)
        d.rectangle([bx, base - hh - 8, bx + 28, base - hh - 2], fill=col)
    f = font(F_CONDEB, 11)
    d.text((x + w * 0.2, base - 48), "16,223", font=f, fill=(200, 60, 50))
    d.text((x + w * 0.56, base - 44), "16,034", font=f, fill=(40, 110, 180))
    f = font(F_CONDEB, 9)
    d.text((x + 5, y + 3), "RECOUNT", font=f, fill=INK)
    _frame(d, x, y, w, h)


def scene_scamraid(d, x, y, w, h):
    """Scam-centre raid: rows of phones seized, police tape."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 58, 74))
    for r in range(3):
        for c in range(5):
            px = x + 10 + c * (w - 20) / 5
            py = y + 12 + r * (h - 30) / 3
            d.rectangle([px, py, px + 11, py + 18], fill=(30, 34, 46),
                        outline=(170, 185, 210))
            d.rectangle([px + 2, py + 3, px + 9, py + 12], fill=(120, 190, 230))
    d.rectangle([x, y + h - 16, x + w, y + h - 9], fill=(250, 205, 80))
    f = font(F_CONDEB, 8)
    d.text((x + 6, y + h - 15), "POLICE · 120 HELD", font=f, fill=INK)
    _frame(d, x, y, w, h)


def scene_bondi(d, x, y, w, h):
    """Bondi at dusk: memorial candles on the sand, surf behind."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 62, 96))
    base = y + h - 16
    d.rectangle([x, base - 10, x + w, base], fill=(90, 140, 180))
    d.rectangle([x, base, x + w, y + h], fill=(232, 212, 168))
    for i in range(7):
        px = x + 12 + i * (w - 24) / 6
        d.rectangle([px - 3, base - 2, px + 3, base + 7], fill=(245, 240, 228))
        d.ellipse([px - 2.5, base - 9, px + 2.5, base - 3], fill=(250, 200, 90))
    f = font(F_CONDEB, 9)
    d.text((x + 5, y + 3), "WE ARE ONE", font=f, fill=GOLD)
    _frame(d, x, y, w, h)


def scene_berlin(d, x, y, w, h):
    """Brandenburg Gate with five ministerial flags."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 232, 240))
    base = y + h - 12
    d.rectangle([x, base, x + w, y + h], fill=(150, 155, 145))
    gx = x + w * 0.2
    gw = w * 0.6
    d.rectangle([gx, base - 34, gx + gw, base - 28], fill=(200, 195, 180), outline=INK)
    for i in range(6):
        px = gx + 3 + i * (gw - 8) / 5
        d.rectangle([px, base - 28, px + 5, base], fill=(200, 195, 180), outline=INK)
    d.polygon([(gx + gw / 2 - 8, base - 34), (gx + gw / 2, base - 44),
               (gx + gw / 2 + 8, base - 34)], fill=(90, 110, 90))
    for i, col in enumerate(((240, 200, 60), (60, 120, 200), (200, 60, 50),
                             (60, 160, 90), (150, 80, 180))):
        px = x + 8 + i * (w - 16) / 5
        d.line([(px, y + 6), (px, y + 16)], fill=INK, width=1)
        d.rectangle([px, y + 6, px + 9, y + 12], fill=col)
    f = font(F_CONDEB, 9)
    d.text((x + 5, y + h - 24), "BERLIN · 13:30", font=f, fill=NAVY)
    _frame(d, x, y, w, h)


def scene_snooker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 90, 55))
    d.rectangle([x + 8, y + 10, x + w - 8, y + h - 10], fill=(40, 120, 70),
                outline=(120, 85, 50), width=4)
    for (cxr, cyr) in ((0.08, 0.12), (0.92, 0.12), (0.08, 0.88), (0.92, 0.88),
                       (0.5, 0.1), (0.5, 0.9)):
        px, py = x + w * cxr, y + h * cyr
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(25, 25, 30))
    for (cxr, cyr, col) in ((0.34, 0.5, (245, 245, 240)), (0.52, 0.46, RED),
                            (0.62, 0.56, (30, 30, 36)), (0.44, 0.62, (245, 200, 60))):
        px, py = x + w * cxr, y + h * cyr
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=col, outline=INK)
    d.line([(x + 12, y + h - 14), (x + w * 0.32, y + h * 0.52)],
           fill=(210, 170, 110), width=3)
    f = font(F_CONDEB, 10)
    d.text((x + 6, y + 3), "YORK · 50TH FINAL", font=f, fill=GOLD)
    _frame(d, x, y, w, h)


def scene_beach(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 205, 235))
    d.ellipse([x + w - 40, y + 6, x + w - 18, y + 26], fill=(250, 215, 90))
    base = y + h - 18
    d.rectangle([x, base, x + w, y + h], fill=(242, 220, 165))
    d.rectangle([x + 10, base - 16, x + w - 10, base - 13], fill=(245, 245, 240))
    for i in range(7):
        nx = x + 14 + i * (w - 28) / 6
        d.line([(nx, base - 16), (nx, base - 2)], fill=(200, 200, 195), width=1)
    bx, by = x + w * 0.62, base - 30
    d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(250, 250, 248), outline=INK)
    d.arc([bx - 8, by - 8, bx + 8, by + 8], 200, 340, fill=RED, width=2)
    for pxr in (0.3, 0.78):
        px = x + w * pxr
        d.ellipse([px - 4, base - 24, px + 4, base - 16], fill=(90, 60, 40))
        d.line([(px, base - 16), (px, base - 4)], fill=(90, 60, 40), width=3)
        d.line([(px, base - 13), (px + 9, base - 20)], fill=(90, 60, 40), width=2)
    f = font(F_CONDEB, 10)
    d.text((x + 6, y + 4), "SALY · FINAL", font=f, fill=NAVY)
    _frame(d, x, y, w, h)


def scene_trophy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(34, 60, 44))
    for i in range(5):
        lx = x + 10 + i * (w - 20) / 4
        d.line([(lx, y + 8), (lx, y + h - 8)], fill=(240, 240, 230), width=1)
    cx, cy = x + w / 2, y + h * 0.42
    d.polygon([(cx - 20, cy - 18), (cx + 20, cy - 18), (cx + 13, cy + 12),
               (cx - 13, cy + 12)], fill=(250, 205, 80), outline=(150, 110, 30))
    d.arc([cx - 30, cy - 18, cx - 12, cy + 2], 90, 270, fill=(250, 205, 80), width=4)
    d.arc([cx + 12, cy - 18, cx + 30, cy + 2], 270, 90, fill=(250, 205, 80), width=4)
    d.rectangle([cx - 4, cy + 12, cx + 4, cy + 20], fill=(200, 160, 60))
    d.rectangle([cx - 14, cy + 20, cx + 14, cy + 26], fill=(120, 90, 40))
    bx = x + w * 0.24
    d.ellipse([bx - 14, cy + 8, bx + 14, cy + 24], fill=(150, 90, 50), outline=INK)
    d.line([(bx - 8, cy + 16), (bx + 8, cy + 16)], fill=(245, 240, 230), width=2)
    f = font(F_CONDEB, 10)
    d.text((x + 6, y + 4), "12-TEAM FIELD", font=f, fill=GOLD)
    _frame(d, x, y, w, h)


SCENES = {"knesset": scene_knesset, "marbles": scene_marbles,
          "mine": scene_mine, "f1car": scene_f1car, "chess": scene_chess,
          "cyprus": scene_cyprus, "nzcount": scene_nzcount,
          "scamraid": scene_scamraid, "bondi": scene_bondi,
          "berlin": scene_berlin, "snooker": scene_snooker,
          "beach": scene_beach, "trophy": scene_trophy}


def draw_scene(d, x, y, w, h, art):
    x, y, w, h = int(x), int(y), int(w), int(h)
    layer = Image.new("RGB", (w, h), PAPER)
    ld = ImageDraw.Draw(layer)
    SCENES[art](ld, 0, 0, w, h)
    d._image.paste(layer, (x, y))
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)


def draw_masthead(d):
    d.rectangle([0, 0, W, 92], fill=NAVY)
    f = font(F_CONDB, 13)
    d.text((MX, 9), "THE WORLD ON MONDAY · EVERY STORY DATED MONDAY",
           font=f, fill=GOLD)
    f = font(F_SERIF_BLACK, 45)
    d.text((MX, 24), "Monday 7 December 2026", font=f, fill=PAPER2)
    f = font(F_CONDB, 13)
    for i, ln in enumerate(("13 MONDAY STORIES · 6 REGIONS",
                            "13 DRAWN SCENES · TIMES UTC")):
        tw = d.textlength(ln, font=f)
        d.text((W - MX - tw, 12 + i * 18), ln, font=f, fill=GOLD)
    f = font(F_SERIF, 16)
    d.text((MX, 73), "Eisenkot's vote · Barrow declared · a mine held hostage",
           font=f, fill=PAPER2)
    d.rectangle([0, 92, W, 96], fill=RED)
    return 96


def draw_numbers(d, y0, height=46):
    f = font(F_CONDEB, 12)
    d.text((MX, y0 + 3), "MONDAY", font=f, fill=RED)
    d.text((MX, y0 + 17), "IN NUMBERS", font=f, fill=RED)
    x = MX + 82
    cell_w = (W - MX - x) / len(NUMBERS)
    for i, (num, cap) in enumerate(NUMBERS):
        cx = x + i * cell_w
        if i:
            d.line([(cx - 8, y0 + 3), (cx - 8, y0 + height - 3)],
                   fill=LINE, width=1)
        f = font(F_SERIF_BLACK, 20)
        d.text((cx, y0), num, font=f, fill=INK)
        nw = d.textlength(num, font=f)
        f = font(F_CONDEB, 10)
        d.text((cx + nw + 2, y0 + 1), str(NUM_REFS[i]), font=f, fill=RED)
        f = font(F_COND, 10.5)
        for j, ln in enumerate(fit_text(d, cap, f, cell_w - 12,
                                        max_lines=2, label="num%d" % i)):
            d.text((cx, y0 + 24 + j * 10), ln, font=f, fill=GREY)
    return y0 + height


def draw_timeline(d, y0, height=19):
    d.rectangle([MX, y0, W - MX, y0 + height], fill=TEAL)
    f = font(F_CONDEB, 12)
    d.text((MX + 8, y0 + 4), "MONDAY TIMELINE UTC", font=f, fill=GOLD)
    f = font(F_COND, 12.5)
    d.text((MX + 178, y0 + 4), TIMELINE, font=f, fill=PAPER2)
    return y0 + height


def _src_line(d, x, y, source, w):
    f = font(F_CONDB, 10.5)
    txt = "%s · %s" % (source, DATE)
    d.text((x, y), txt, font=f, fill=TEAL)


def draw_lead(d, y0, height=196):
    x, w = MX, CW
    d.rectangle([x, y0, x + w, y0 + height], fill=PAPER2, outline=LINE)
    d.rectangle([x, y0, x + w, y0 + 5], fill=RED)
    sw = 330
    draw_scene(d, x + w - sw - 12, y0 + 14, sw, 138, LEAD["art"])
    tx = x + 14
    tw = w - sw - 40
    f = font(F_CONDEB, 13)
    d.text((tx, y0 + 12), "LEAD STORY · " + LEAD["kicker"], font=f, fill=RED)
    f = font(F_SERIF_BLACK, 27)
    yy = y0 + 29
    for ln in fit_text(d, LEAD["head"], f, tw, max_lines=3, label="leadhead"):
        d.text((tx, yy), ln, font=f, fill=INK)
        yy += 28
    f = font(F_SERIF, 14.5)
    for ln in fit_text(d, LEAD["body"], f, tw, max_lines=5, label="leadbody"):
        d.text((tx, yy + 2), ln, font=f, fill=INK)
        yy += 15.5
    why_lines = fit_text(d, LEAD["why"], font(F_SERIF_BOLD, 12.5),
                         tw - 16, max_lines=2, label="leadwhy")
    box_h = 13 + len(why_lines) * 15 + 8
    d.rectangle([tx, yy + 3, tx + tw, yy + 3 + box_h],
                fill=(238, 240, 246), outline=NAVY, width=1)
    d.rectangle([tx, yy + 3, tx + 4, yy + 3 + box_h], fill=RED)
    f = font(F_CONDEB, 10.5)
    d.text((tx + 10, yy + 6), "WHY IT MATTERS", font=f, fill=RED)
    f = font(F_SERIF_BOLD, 12.5)
    wy = yy + 18
    for ln in why_lines:
        d.text((tx + 10, wy), ln, font=f, fill=NAVY)
        wy += 15
    yy += 3 + box_h
    f = font(F_CONDEB, 17)
    d.text((tx, y0 + height - 23), LEAD["stat"], font=f, fill=RED)
    _src_line(d, tx + 210, y0 + height - 20, LEAD["source"], tw - 210)
    f = font(F_COND, 11)
    for j, ln in enumerate(fit_text(d, LEAD["cap"], f, sw, max_lines=2,
                                    label="leadcap")):
        d.text((x + w - sw - 12, y0 + 158 + j * 13), ln, font=f, fill=GREY)
    return y0 + height


def draw_leads(d, y0, height=160):
    gap = 10
    cw = (CW - 2 * gap) / 3
    for i, lead in enumerate(LEADS):
        x = MX + i * (cw + gap)
        d.rectangle([x, y0, x + cw, y0 + height], fill=PAPER2, outline=LINE)
        draw_scene(d, x + 8, y0 + 8, int(cw - 16), 46, lead["art"])
        tx = x + 10
        tw = cw - 20
        f = font(F_CONDEB, 11)
        d.text((tx, y0 + 58), "%d · %s" % (lead["n"], lead["kicker"]),
               font=f, fill=RED)
        f = font(F_SERIF_BOLD, 15)
        yy = y0 + 72
        for ln in fit_text(d, lead["head"], f, tw, max_lines=2,
                           label="lh%d" % lead["n"]):
            d.text((tx, yy), ln, font=f, fill=INK)
            yy += 18
        f = font(F_REG, 11)
        for ln in fit_text(d, lead["body"], f, tw, max_lines=2,
                           label="lb%d" % lead["n"]):
            d.text((tx, yy + 1), ln, font=f, fill=INK)
            yy += 12.5
        f = font(F_CONDEB, 13)
        sy = max(yy + 2, y0 + height - 32)
        d.text((tx, sy), lead["stat"], font=f, fill=NAVY)
        _src_line(d, tx, sy + 16, lead["source"], tw)
    return y0 + height


def draw_grid(d, y0, height=224):
    gap = 10
    cols, rows = 3, 3
    cw = (CW - (cols - 1) * gap) / cols
    rh = (height - (rows - 1) * gap) / rows
    for i, item in enumerate(GRID):
        r, c = divmod(i, cols)
        x = MX + c * (cw + gap)
        y = y0 + r * (rh + gap)
        d.rectangle([x, y, x + cw, y + rh], fill=PAPER2, outline=LINE)
        draw_scene(d, x + 6, y + 6, 80, int(rh - 34), item["art"])
        tx = x + 92
        tw = cw - 100
        f = font(F_CONDEB, 10)
        d.text((tx, y + 5), "%d · %s" % (item["n"], item["kicker"]),
               font=f, fill=RED)
        f = font(F_CONDB, 8.5)
        stxt = "%s · %s" % (item["source"], DATE)
        tw2 = d.textlength(stxt, font=f)
        d.text((x + cw - 8 - tw2, y + 6), stxt, font=f, fill=TEAL)
        f = font(F_SERIF_BOLD, 12.5)
        yy = y + 17
        for ln in fit_text(d, item["head"], f, tw, max_lines=2,
                           label="gh%d" % item["n"]):
            d.text((tx, yy), ln, font=f, fill=INK)
            yy += 13.5
        f = font(F_REG, 10)
        for ln in fit_text(d, item["body"], f, tw, max_lines=2,
                           label="gb%d" % item["n"]):
            d.text((tx, yy + 1), ln, font=f, fill=INK)
            yy += 11
        f = font(F_CONDEB, 11)
        d.text((x + 8, y + rh - 16), item["stat"], font=f, fill=NAVY)
    return y0 + height


def draw_briefs(d, y0, height=48):
    d.rectangle([MX, y0, W - MX, y0 + height], fill=(240, 244, 248),
                outline=LINE)
    f = font(F_CONDEB, 11.5)
    d.text((MX + 10, y0 + 5), "MONDAY BRIEFS — MORE OF TODAY, EACH SOURCED",
           font=f, fill=TEAL)
    gap = 10
    cw = (CW - 20 - 2 * gap) / 3
    for i, (reg, txt, src) in enumerate(BRIEFS):
        r, c = divmod(i, 3)
        x = MX + 10 + c * (cw + gap)
        y = y0 + 20 + r * 16
        f = font(F_CONDEB, 10)
        d.text((x, y), reg, font=f, fill=RED)
        rw = d.textlength(reg, font=f) + 6
        f = font(F_COND, 10.5)
        for j, ln in enumerate(fit_text(d, txt + " (" + src + " · " + DATE + ")",
                                        f, cw - rw, max_lines=1,
                                        label="br%d" % i)):
            d.text((x + rw, y + j * 11), ln, font=f, fill=INK)
    return y0 + height


def draw_background(d, y0, height=62):
    d.rectangle([MX, y0, W - MX, y0 + height], fill=(238, 233, 220),
                outline=LINE)
    f = font(F_CONDEB, 12)
    d.text((MX + 10, y0 + 6),
           "BACKGROUND — EARLIER THIS WEEK (NOT MONDAY NEWS)",
           font=f, fill=GREY)
    gap = 10
    cw = (CW - 20 - 2 * gap) / 3
    for i, (dt, txt, src) in enumerate(BACKGROUND):
        r, c = divmod(i, 3)
        x = MX + 10 + c * (cw + gap)
        y = y0 + 21 + r * 23
        f = font(F_CONDEB, 10.5)
        d.text((x, y), dt, font=f, fill=RED)
        f = font(F_COND, 11)
        for j, ln in enumerate(fit_text(d, txt + " (" + src + ")", f,
                                        cw - 44, max_lines=2,
                                        label="bg%d" % i)):
            d.text((x + 44, y + j * 11), ln, font=f, fill=INK)
    return y0 + height


def draw_map(d, y0, height=96):
    map_w = 624
    d.rectangle([MX, y0, MX + map_w, y0 + height], fill=SEA, outline=LINE)
    import json
    with open(os.path.join(HERE, "continents.json")) as fh:
        continents = json.load(fh)
    mx0, my0 = MX + 8, y0 + 6
    mw, mh = map_w - 16, height - 12

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * mw, my0 + (72 - lat) / 112 * mh)

    for poly in continents:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    f = font(F_CONDEB, 10)
    for lon, lat, n in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=PAPER2)
        t = str(n)
        tw = d.textlength(t, font=f)
        d.text((px - tw / 2, py - 6), t, font=f, fill=PAPER2)
    f = font(F_CONDEB, 11)
    lbl = "WHERE MONDAY HAPPENS — STORY NUMBERS 1–13"
    lw = d.textlength(lbl, font=f)
    d.rectangle([MX + 300, y0 + height - 22, MX + 308 + lw,
                 y0 + height - 5], fill=PAPER2, outline=LINE)
    d.text((MX + 304, y0 + height - 19), lbl, font=f, fill=NAVY)
    ix = MX + map_w + 10
    d.rectangle([ix, y0, W - MX, y0 + height], fill=PAPER2, outline=LINE)
    f = font(F_CONDEB, 11)
    d.text((ix + 10, y0 + 7), "STORY INDEX", font=f, fill=RED)
    f = font(F_COND, 10)
    fb = font(F_CONDB, 10)
    col_w = (W - MX - ix - 16) / 2
    for i, name in enumerate(INDEX):
        c, r = divmod(i, 7)
        x = ix + 10 + c * col_w
        y = y0 + 24 + r * 11.4
        d.text((x, y), str(i + 1), font=fb, fill=RED)
        d.text((x + 17, y), name, font=f, fill=INK)
    return y0 + height


def draw_footer(d, y):
    f = font(F_COND, 11)
    d.text((MX, y),
           "Compiled Monday 7 December 2026 (UTC) from the sources named "
           "on each story. Sunday results are reported as Monday news "
           "with their timing stated; earlier stories appear only in "
           "the labelled background strip.", font=f, fill=GREY)
    return y + 16


def main():
    genlib.reset_warnings()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = draw_masthead(d)
    y = draw_numbers(d, y + 6) + 4
    y = draw_timeline(d, y) + 6
    y = draw_lead(d, y) + 6
    y = draw_leads(d, y) + 6
    y = draw_grid(d, y) + 6
    y = draw_briefs(d, y) + 6
    y = draw_background(d, y) + 6
    y = draw_map(d, y) + 4
    y = draw_footer(d, y)
    print("footer ends at", y, "of", H)
    out = os.path.join(HERE, "entry.png")
    img.save(out)
    data = open(out, "rb").read()
    print("entry.png", len(data), "bytes sha256", hashlib.sha256(data).hexdigest())
    print("warnings:", len(genlib.WARNINGS))


if __name__ == "__main__":
    main()
