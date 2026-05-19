"""
Our Connected World – BBC-style Interactive Topic Explorer
Grade 4 Reading | Falling text background + click-to-reveal topic cards
"""

import pygame
import pygame.gfxdraw
import random
import math
import sys

pygame.init()

# ─── Screen: fullscreen, logical canvas 1280×720 ───────────────────────────────
W, H = 1280, 720                                   # logical game resolution
real_screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
SW, SH = real_screen.get_size()                    # actual display pixels
screen = pygame.Surface((W, H))                    # draw everything here, scale at end
pygame.display.set_caption("Our Connected World – BBC News Style")
clock = pygame.time.Clock()
FPS = 60

# ─── Palette ───────────────────────────────────────────────────────────────────
BBC_RED    = (204,  20,  20)
DARK_BG    = (  7,   9,  22)
NAVY       = ( 14,  18,  42)
WHITE      = (255, 255, 255)
PALE_BLUE  = (170, 205, 255)
MID_GRAY   = (120, 130, 160)

# ─── Fonts ─────────────────────────────────────────────────────────────────────
def make_font(size, bold=False):
    for name in ["Segoe UI", "Arial", "Calibri", "DejaVu Sans"]:
        try:
            return pygame.font.SysFont(name, size, bold=bold)
        except Exception:
            pass
    return pygame.font.Font(None, size)

F_RAIN   = make_font(15)
F_SMALL  = make_font(17)
F_MED    = make_font(21)
F_LARGE  = make_font(26, bold=True)
F_TITLE  = make_font(36, bold=True)
F_HERO   = make_font(44, bold=True)
F_BTN    = make_font(14, bold=True)
F_HINT   = make_font(16)

# ─── Words for falling rain (from document vocabulary) ─────────────────────────
RAIN_WORDS = [
    "Our Connected World", "Plants", "Animals", "Humans", "Water", "Air",
    "Soil", "Sunlight", "Energy", "Life", "Photosynthesis", "Oxygen",
    "Pollination", "Biodiversity", "Ecosystem", "Interdependence",
    "Climate Change", "Pollution", "Renewable Energy", "Technology",
    "Health", "Hygiene", "Nature", "Earth", "Solar Energy", "Wind Power",
    "Digital Citizen", "Food Chain", "Habitat", "Vertebrates",
    "Invertebrates", "Greenhouse Gas", "Fossil Fuels", "Seeds", "Roots",
    "Leaves", "Forest", "Ocean", "Balance", "Life Cycle", "Connected",
    "Protect", "Recycle", "Sustainable", "Responsibility", "Science",
    "Future", "Bees", "Butterflies", "Microorganisms", "Backbone",
    "Atmosphere", "Clean Water", "Sea Level", "Temperature", "Universe",
    "Fungi", "Minerals", "Nutrients", "Photosynthesis", "Ecosystem",
    "Decomposer", "Producer", "Consumer", "Habitat", "Adaptation",
]

# ─── 9 Topics from the document ────────────────────────────────────────────────
TOPICS = [
    {
        "name": "Plants &\nPhotosynthesis",
        "display_name": "Plants & Photosynthesis",
        "subtitle": "How plants make food and oxygen",
        "color": (30, 130, 40),
        "accent": (130, 230, 130),
        "icon": "plant",
        "pos": (200, 220),
        "description": (
            "Plants use sunlight, water, and air to produce food through photosynthesis. "
            "During this process they release oxygen that all living things need to breathe."
        ),
        "facts": [
            "Roots absorb water and minerals from the soil",
            "Leaves capture sunlight to manufacture food",
            "Photosynthesis releases oxygen into the air",
            "Plants provide fruits, vegetables, seeds, and grains",
        ],
        "keywords": ["Photosynthesis", "Oxygen", "Roots", "Leaves", "Soil"],
    },
    {
        "name": "Pollination\n& Flowers",
        "display_name": "Pollination & Flowers",
        "subtitle": "How plants reproduce",
        "color": (195, 115, 10),
        "accent": (255, 215, 100),
        "icon": "bee",
        "pos": (490, 185),
        "description": (
            "Flowers need pollination to make seeds and fruits. Bees, butterflies, "
            "birds, and wind carry pollen from flower to flower, completing the life cycle."
        ),
        "facts": [
            "Bees and butterflies are the key pollinators",
            "Wind can carry pollen between flowers",
            "Seeds land in soil, germinate, and grow into new plants",
            "Pollination is a key stage in the plant life cycle",
        ],
        "keywords": ["Pollen", "Bees", "Butterflies", "Seeds", "Life Cycle"],
    },
    {
        "name": "Animals &\nBiodiversity",
        "display_name": "Animals & Biodiversity",
        "subtitle": "The variety of life on Earth",
        "color": (25, 95, 175),
        "accent": (130, 195, 245),
        "icon": "animal",
        "pos": (790, 205),
        "description": (
            "Biodiversity means the variety of living things on Earth. Animals are "
            "either vertebrates (with backbones) or invertebrates (without backbones)."
        ),
        "facts": [
            "Vertebrates: dogs, fish, birds, frogs, and humans",
            "Invertebrates: butterflies, worms, spiders, and snails",
            "Animals help pollinate plants and spread seeds",
            "Even tiny animals are vital links in food chains",
        ],
        "keywords": ["Biodiversity", "Vertebrates", "Invertebrates", "Food Chain"],
    },
    {
        "name": "Ecosystems &\nInterdependence",
        "display_name": "Ecosystems & Interdependence",
        "subtitle": "Living things working together",
        "color": (0, 118, 105),
        "accent": (80, 220, 190),
        "icon": "forest",
        "pos": (1080, 220),
        "description": (
            "An ecosystem is a community of living and non-living things. Plants and "
            "animals depend on each other — a relationship called interdependence."
        ),
        "facts": [
            "Forests, ponds, oceans, and farms are all ecosystems",
            "Plants give animals food, oxygen, and shelter",
            "Animals spread seeds and pollinate flowers",
            "Cutting too many trees destroys animal habitats",
        ],
        "keywords": ["Ecosystem", "Interdependence", "Habitat", "Shelter"],
    },
    {
        "name": "Water & Air\nPollution",
        "display_name": "Water & Air Pollution",
        "subtitle": "Threats to our environment",
        "color": (25, 75, 180),
        "accent": (110, 175, 245),
        "icon": "water",
        "pos": (200, 470),
        "description": (
            "Humans need clean water and air to survive. Plastic waste, chemicals, "
            "and factory emissions are polluting rivers, oceans, and the atmosphere."
        ),
        "facts": [
            "People need clean water for drinking, cooking, and health",
            "Plastic waste is choking rivers and oceans worldwide",
            "Cars, factories, and burning trash pollute the air",
            "Air pollution can damage lungs and harm the environment",
        ],
        "keywords": ["Pollution", "Plastic Waste", "Clean Water", "Emissions"],
    },
    {
        "name": "Climate\nChange",
        "display_name": "Climate Change",
        "subtitle": "How Earth is getting warmer",
        "color": (175, 38, 38),
        "accent": (245, 155, 130),
        "icon": "climate",
        "pos": (490, 535),
        "description": (
            "Climate change occurs when greenhouse gases trap heat in the atmosphere. "
            "Burning fossil fuels raises temperatures and threatens life everywhere on Earth."
        ),
        "facts": [
            "Greenhouse gases come from coal, oil, and natural gas",
            "Rising temperatures are causing sea levels to rise",
            "Storms are becoming stronger and more frequent",
            "Animal habitats are being lost as temperatures climb",
        ],
        "keywords": ["Greenhouse Gas", "Fossil Fuels", "Sea Level", "Warming"],
    },
    {
        "name": "Renewable\nEnergy",
        "display_name": "Renewable Energy",
        "subtitle": "Clean power for our future",
        "color": (175, 135, 0),
        "accent": (255, 228, 80),
        "icon": "solar",
        "pos": (790, 535),
        "description": (
            "Renewable energy from sunlight, wind, and water can replace fossil fuels. "
            "Solar panels and wind turbines generate clean electricity with far less pollution."
        ),
        "facts": [
            "Solar panels convert sunlight directly into electricity",
            "Wind and water are endlessly renewable natural sources",
            "Renewable energy creates far less pollution than fossil fuels",
            "Electric vehicles and solar rooftops help protect Earth",
        ],
        "keywords": ["Solar Energy", "Wind Power", "Electric", "Sustainable"],
    },
    {
        "name": "Technology &\nDigital Life",
        "display_name": "Technology & Digital Life",
        "subtitle": "Using technology responsibly",
        "color": (110, 72, 195),
        "accent": (195, 160, 245),
        "icon": "tech",
        "pos": (1080, 470),
        "description": (
            "Technology helps humans protect the Earth and learn better. Students must "
            "be good digital citizens: safe, kind, and responsible online."
        ),
        "facts": [
            "AI, EVs, and smart farming help solve environmental problems",
            "Computers and tablets help students research and learn",
            "Good digital citizens: use technology safely and kindly",
            "Never copy others' work or share private information online",
        ],
        "keywords": ["AI", "Digital Citizen", "Internet", "Responsible"],
    },
    {
        "name": "Health &\nHygiene",
        "display_name": "Health & Hygiene",
        "subtitle": "Taking care of body and mind",
        "color": (175, 58, 38),
        "accent": (245, 145, 110),
        "icon": "health",
        "pos": (640, 620),
        "description": (
            "A healthy body and mind help people learn, work, and make good decisions. "
            "Children should eat well, exercise regularly, sleep early, and keep good hygiene."
        ),
        "facts": [
            "Eat a balanced diet and drink enough water every day",
            "Exercise keeps the body strong and the brain focused",
            "Washing hands regularly prevents germs and disease",
            "Sleep early — rest is essential for a healthy mind",
        ],
        "keywords": ["Balanced Diet", "Exercise", "Hygiene", "Sleep"],
    },
]

HEADER_H = 68  # height of BBC-style top bar


# ─── Falling word sprite ────────────────────────────────────────────────────────
class FallingWord:
    COLORS = [
        (220, 230, 255),  # pale white-blue  (most common)
        (160, 200, 255),  # light blue
        (255, 180, 180),  # soft red (BBC accent)
        (180, 255, 200),  # pale green
    ]

    def __init__(self, x: int):
        self.x = x + random.randint(-18, 18)
        self.y = float(random.randint(-H, -10))
        self.word = random.choice(RAIN_WORDS)
        self.speed = random.uniform(0.6, 2.2)
        self.base_alpha = random.randint(55, 210)
        self.color = random.choice(self.COLORS)
        self.scale = random.uniform(0.75, 1.25)
        # Pre-render at chosen scale
        sz = int(15 * self.scale)
        sz = max(11, min(sz, 22))
        self._font = make_font(sz)
        self._surf = self._font.render(self.word, True, self.color)

    def update(self):
        self.y += self.speed

    def is_gone(self) -> bool:
        return self.y > H + 30

    def draw(self, target, dimmed: bool):
        alpha = max(50, self.base_alpha // 2) if dimmed else self.base_alpha
        self._surf.set_alpha(alpha)
        target.blit(self._surf, (self.x - self._surf.get_width() // 2, int(self.y)))


# ─── Rain manager ──────────────────────────────────────────────────────────────
class TextRain:
    COL_SPACING = 72

    def __init__(self):
        self.columns = list(range(36, W, self.COL_SPACING))
        self.words: list[FallingWord] = []
        self._timer = 0
        # Seed the screen
        for col in self.columns:
            for _ in range(random.randint(1, 4)):
                w = FallingWord(col)
                w.y = random.uniform(-H, H)
                self.words.append(w)

    def update(self):
        self._timer += 1
        if self._timer >= 6:
            self._timer = 0
            col = random.choice(self.columns)
            self.words.append(FallingWord(col))
        for w in self.words:
            w.update()
        self.words = [w for w in self.words if not w.is_gone()]

    def draw(self, target, dimmed: bool):
        for w in self.words:
            w.draw(target, dimmed)


# ─── Icon drawing ──────────────────────────────────────────────────────────────
def draw_icon(surf, kind: str, cx: int, cy: int, size: int, color):
    s = max(size // 2, 10)
    c = color  # accent color

    if kind == "plant":
        # Stem
        pygame.draw.rect(surf, (80, 180, 80), (cx - 3, cy - s // 4, 6, s))
        # Left leaf
        lpts = [(cx, cy - s // 3), (cx - s, cy - s // 2), (cx, cy + s // 5)]
        pygame.draw.polygon(surf, c, lpts)
        # Right leaf
        rpts = [(cx, cy - s // 3), (cx + s, cy - s // 2), (cx, cy + s // 5)]
        pygame.draw.polygon(surf, c, rpts)
        # Flower petals
        for ang in range(0, 360, 60):
            px = cx + int(s // 2 * math.cos(math.radians(ang)))
            py = (cy - s) + int(s // 2 * math.sin(math.radians(ang)))
            pygame.draw.circle(surf, c, (px, py), s // 4)
        pygame.draw.circle(surf, (255, 230, 50), (cx, cy - s), s // 3)

    elif kind == "bee":
        # Body
        body_r = pygame.Rect(cx - s // 2, cy - s // 3, s, int(s * 0.65))
        pygame.draw.ellipse(surf, (240, 195, 0), body_r)
        # Stripes
        for i in range(3):
            sy = cy - s // 3 + i * (s // 4)
            pygame.draw.line(surf, (30, 20, 10), (cx - s // 2, sy), (cx + s // 2, sy), 2)
        # Wings (semi-transparent via gfxdraw)
        wing_col = (*c, 160)
        pygame.gfxdraw.filled_ellipse(surf, cx - s // 4, cy - s // 2, s // 3, s // 4, wing_col)
        pygame.gfxdraw.filled_ellipse(surf, cx + s // 4, cy - s // 2, s // 3, s // 4, wing_col)
        # Stinger
        stinger = [(cx, cy + s // 3), (cx - 4, cy + s // 3 + 9), (cx + 4, cy + s // 3 + 9)]
        pygame.draw.polygon(surf, (60, 40, 10), stinger)
        # Eye
        pygame.draw.circle(surf, (20, 20, 20), (cx + s // 3, cy - s // 5), 3)

    elif kind == "animal":
        # Body
        pygame.draw.ellipse(surf, c, (cx - s // 2, cy - s // 5, s, int(s * 0.55)))
        # Head
        pygame.draw.circle(surf, c, (cx + s // 3, cy - s // 4), s // 3)
        # Ear
        pygame.draw.polygon(surf, c, [
            (cx + s // 6, cy - s // 2),
            (cx + s // 4 + 4, cy - s // 4 + 6),
            (cx + s // 2, cy - s // 3),
        ])
        # Tail
        tail = [(cx - s // 2, cy), (cx - s + 4, cy - s // 3), (cx - s + 9, cy - s // 2 + 5)]
        pygame.draw.lines(surf, c, False, tail, 4)
        # Eye
        pygame.draw.circle(surf, WHITE, (cx + s // 2 - 2, cy - s // 4 - 2), 3)
        pygame.draw.circle(surf, (20, 20, 20), (cx + s // 2 - 2, cy - s // 4 - 2), 1)

    elif kind == "forest":
        offsets = [(-s // 2, 8), (0, -6), (s // 2, 8)]
        for i, (ox, oy) in enumerate(offsets):
            h = s - abs(i - 1) * 8
            # Trunk
            pygame.draw.rect(surf, (110, 70, 35), (cx + ox - 3, cy + h // 5 + oy, 6, h // 3))
            # Canopy layers
            for layer in range(3):
                lw = h // 2 - layer * 7
                if lw < 4:
                    continue
                pts = [
                    (cx + ox, cy - h // 2 + layer * 9 + oy),
                    (cx + ox - lw, cy + h // 4 - layer * 9 + oy),
                    (cx + ox + lw, cy + h // 4 - layer * 9 + oy),
                ]
                shade = tuple(max(0, v - layer * 20) for v in c)
                pygame.draw.polygon(surf, shade, pts)

    elif kind == "water":
        # Waves
        for i in range(3):
            wy = cy - s // 2 + i * (s // 3)
            pts = []
            for dx in range(-s, s + 1, 5):
                wpy = wy + int(5 * math.sin(math.radians(dx * 18 + i * 60)))
                pts.append((cx + dx, wpy))
            if len(pts) >= 2:
                pygame.draw.lines(surf, c, False, pts, 3)
        # Droplet
        pygame.draw.circle(surf, c, (cx, cy + s // 6), s // 4)
        drop = [(cx, cy + s // 2), (cx - s // 4, cy + s // 6 + s // 4 - 2),
                (cx + s // 4, cy + s // 6 + s // 4 - 2)]
        pygame.draw.polygon(surf, c, drop)

    elif kind == "climate":
        # Thermometer
        pygame.draw.rect(surf, (220, 220, 230), (cx + s // 4 - 4, cy - s // 2, 8, s))
        pygame.draw.circle(surf, (220, 60, 60), (cx + s // 4, cy + s // 2), 9)
        pygame.draw.rect(surf, (220, 60, 60), (cx + s // 4 - 3, cy + s // 6, 6, s // 2 - 4))
        # Sun
        sc = (255, 200, 30)
        pygame.draw.circle(surf, sc, (cx - s // 3, cy - s // 3), s // 3)
        for ang in range(0, 360, 45):
            ex = (cx - s // 3) + int(s // 2 * math.cos(math.radians(ang)))
            ey = (cy - s // 3) + int(s // 2 * math.sin(math.radians(ang)))
            pygame.draw.line(surf, sc, (cx - s // 3, cy - s // 3), (ex, ey), 2)

    elif kind == "solar":
        # Sun
        sc = (255, 225, 30)
        pygame.draw.circle(surf, sc, (cx, cy - s // 2 - 6), s // 3)
        for ang in range(0, 360, 45):
            ex = cx + int((s // 2 + 4) * math.cos(math.radians(ang)))
            ey = (cy - s // 2 - 6) + int((s // 2 + 4) * math.sin(math.radians(ang)))
            pygame.draw.line(surf, sc, (cx, cy - s // 2 - 6), (ex, ey), 2)
        # Panel
        pr = pygame.Rect(cx - s // 2, cy - s // 5, s, s // 2)
        pygame.draw.rect(surf, (25, 70, 170), pr, border_radius=3)
        pygame.draw.rect(surf, c, pr, 2, border_radius=3)
        for pr_row in range(2):
            for pr_col in range(2):
                cell = pygame.Rect(
                    cx - s // 2 + 4 + pr_col * (s // 2 - 3),
                    cy - s // 5 + 4 + pr_row * (s // 4 - 2),
                    s // 2 - 7, s // 4 - 5,
                )
                pygame.draw.rect(surf, (45, 110, 210), cell)

    elif kind == "tech":
        # Monitor
        mon = pygame.Rect(cx - s // 2, cy - s // 2, s, int(s * 0.65))
        pygame.draw.rect(surf, (30, 35, 75), mon, border_radius=4)
        pygame.draw.rect(surf, c, mon, 2, border_radius=4)
        # Dots on screen (matrix feel)
        for row in range(3):
            for col in range(5):
                dx = cx - s // 2 + 7 + col * (s // 5)
                dy = cy - s // 2 + 7 + row * (int(s * 0.65) // 4)
                pygame.draw.circle(surf, c, (dx, dy), 2)
        # Stand
        pygame.draw.rect(surf, (55, 60, 100), (cx - 4, cy + int(s * 0.15), 8, s // 4))
        pygame.draw.rect(surf, (55, 60, 100), (cx - s // 3, cy + int(s * 0.4), s * 2 // 3, 5))

    elif kind == "health":
        # Heart
        hs = int(s * 0.65)
        pygame.draw.circle(surf, c, (cx - hs // 4, cy - hs // 5), hs // 3)
        pygame.draw.circle(surf, c, (cx + hs // 4, cy - hs // 5), hs // 3)
        pts = [
            (cx - hs // 2 - 2, cy - hs // 6),
            (cx + hs // 2 + 2, cy - hs // 6),
            (cx, cy + hs // 2),
        ]
        pygame.draw.polygon(surf, c, pts)
        # Cross
        cw, ch = 5, int(s * 0.45)
        pygame.draw.rect(surf, WHITE, (cx - cw // 2, cy - ch // 2 - s // 3, cw, ch))
        pygame.draw.rect(surf, WHITE, (cx - ch // 2, cy - cw // 2 - s // 3, ch, cw))


# ─── Topic circle button ────────────────────────────────────────────────────────
BTN_R = 50  # base radius


def draw_button(surf, topic: dict, hovered: bool):
    cx, cy = topic["pos"]
    r = BTN_R + (4 if hovered else 0)
    col = topic["color"]
    acc = topic["accent"]

    # Glow
    if hovered:
        for gr in range(r + 30, r, -5):
            ga = int(35 * (1 - (gr - r) / 30))
            pygame.gfxdraw.filled_circle(surf, cx, cy, gr, (*acc, ga))

    # Shadow
    pygame.gfxdraw.filled_circle(surf, cx + 3, cy + 3, r, (0, 0, 0, 90))
    # Fill
    pygame.draw.circle(surf, col, (cx, cy), r)
    # Border ring
    pygame.draw.circle(surf, acc, (cx, cy), r, 3)

    # Icon
    draw_icon(surf, topic["icon"], cx, cy, r - 8, acc)

    # Label below
    lines = topic["name"].split("\n")
    line_h = 18
    for i, line in enumerate(lines):
        offset_y = r + 7 + i * line_h
        txt = F_BTN.render(line, True, WHITE)
        surf.blit(txt, (cx - txt.get_width() // 2, cy + offset_y))


# ─── Topic card ────────────────────────────────────────────────────────────────
CARD_W, CARD_H = 960, 510
CARD_X = (W - CARD_W) // 2
CARD_Y = max(HEADER_H + 8, (H - CARD_H) // 2)
IMG_W  = 360          # left image column width
HDR_H  = 68           # card header height
TXT_X  = CARD_X + IMG_W + 16   # text column start
TXT_W  = CARD_W - IMG_W - 24   # text column width


def load_topic_images() -> dict:
    """Load topic images from disk; return dict {icon_key: Surface}."""
    images = {}
    img_h = CARD_H - HDR_H
    for key in ("plant","bee","animal","forest","water","climate","solar","tech","health"):
        path = f"images/{key}.jpg"
        try:
            raw = pygame.image.load(path).convert()
            images[key] = pygame.transform.smoothscale(raw, (IMG_W, img_h))
        except Exception:
            # Fallback: colored placeholder
            fb = pygame.Surface((IMG_W, img_h))
            fb.fill((30, 30, 60))
            images[key] = fb
    return images


def wrap_text(text: str, font, max_width: int) -> list[str]:
    words = text.split()
    lines, current = [], ""
    for word in words:
        candidate = current + (" " if current else "") + word
        if font.size(candidate)[0] > max_width:
            if current:
                lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines


def draw_card(surf, topic: dict, images: dict):
    col = topic["color"]
    acc = topic["accent"]
    img_h = CARD_H - HDR_H

    # ── Card background (semi-transparent — rain visible through) ──
    bg = pygame.Surface((CARD_W, CARD_H), pygame.SRCALPHA)
    bg.fill((8, 10, 28, 188))
    surf.blit(bg, (CARD_X, CARD_Y))

    # ── Real photo — left column ──
    img = images.get(topic["icon"])
    if img:
        surf.blit(img, (CARD_X, CARD_Y + HDR_H))
    # Gradient overlay on image edge (blend into text column)
    fade = pygame.Surface((40, img_h), pygame.SRCALPHA)
    for x in range(40):
        alpha = int(188 * (x / 40))
        pygame.draw.line(fade, (8, 10, 28, alpha), (x, 0), (x, img_h))
    surf.blit(fade, (CARD_X + IMG_W - 40, CARD_Y + HDR_H))

    # ── Header band ──
    pygame.draw.rect(surf, col, (CARD_X, CARD_Y, CARD_W, HDR_H))
    pygame.draw.rect(surf, BBC_RED, (CARD_X, CARD_Y, 8, HDR_H))   # red stripe
    pygame.draw.rect(surf, acc, (CARD_X, CARD_Y + HDR_H - 3, CARD_W, 3))  # accent line

    # Title & subtitle in header
    title_s = F_TITLE.render(topic["display_name"], True, WHITE)
    surf.blit(title_s, (CARD_X + 18, CARD_Y + 8))
    sub_s = F_MED.render(topic["subtitle"], True, acc)
    surf.blit(sub_s, (CARD_X + 18, CARD_Y + 46))

    # Icon in header right
    draw_icon(surf, topic["icon"], CARD_X + CARD_W - 44, CARD_Y + HDR_H // 2, 56, acc)

    # ── Text column (right side) ──
    yp = CARD_Y + HDR_H + 12

    # Description
    for line in wrap_text(topic["description"], F_SMALL, TXT_W):
        s = F_SMALL.render(line, True, (205, 218, 245))
        surf.blit(s, (TXT_X, yp))
        yp += 21
    yp += 8

    pygame.draw.line(surf, (*acc, 90), (TXT_X, yp), (CARD_X + CARD_W - 14, yp), 1)
    yp += 10

    # Key Facts
    fl = F_LARGE.render("Key Facts", True, acc)
    surf.blit(fl, (TXT_X, yp))
    yp += 30
    for fact in topic["facts"]:
        pygame.draw.circle(surf, acc, (TXT_X + 8, yp + 9), 5)
        surf.blit(F_SMALL.render(fact, True, WHITE), (TXT_X + 22, yp))
        yp += 24
    yp += 8

    pygame.draw.line(surf, (*acc, 90), (TXT_X, yp), (CARD_X + CARD_W - 14, yp), 1)
    yp += 10

    # Keywords
    surf.blit(F_MED.render("Key Words:", True, acc), (TXT_X, yp))
    yp += 26
    kx = TXT_X
    for kw in topic["keywords"]:
        ks = F_SMALL.render(kw, True, col)
        pw = ks.get_width() + 20
        if kx + pw > CARD_X + CARD_W - 12:
            kx = TXT_X
            yp += 30
        pygame.draw.rect(surf, acc, (kx, yp, pw, 25), border_radius=12)
        surf.blit(ks, (kx + 10, yp + 4))
        kx += pw + 8

    # ── Close button ──
    close_cx = CARD_X + CARD_W - 22
    close_cy = CARD_Y + 16
    pygame.draw.circle(surf, (180, 40, 40), (close_cx, close_cy), 14)
    pygame.draw.circle(surf, (240, 100, 80), (close_cx, close_cy), 14, 2)
    xs = F_MED.render("✕", True, WHITE)
    surf.blit(xs, (close_cx - xs.get_width() // 2, close_cy - xs.get_height() // 2))

    # ── Card border ──
    pygame.draw.rect(surf, acc, (CARD_X, CARD_Y, CARD_W, CARD_H), 2)

    return close_cx, close_cy, 16


# ─── Helpers ───────────────────────────────────────────────────────────────────
def dist(px, py, cx, cy) -> float:
    return math.hypot(px - cx, py - cy)


def draw_header(surf):
    pygame.draw.rect(surf, NAVY, (0, 0, W, HEADER_H))
    pygame.draw.rect(surf, BBC_RED, (0, 0, 10, HEADER_H))
    pygame.draw.rect(surf, BBC_RED, (0, HEADER_H - 4, W, 4))
    hero_s = F_HERO.render("OUR CONNECTED WORLD", True, WHITE)
    surf.blit(hero_s, (28, 10))
    sub_s = F_MED.render("Grade 4 Reading  •  Topics Explorer", True, PALE_BLUE)
    surf.blit(sub_s, (28, 46))


# ─── Main loop ─────────────────────────────────────────────────────────────────
def main():
    rain = TextRain()
    selected: dict | None = None
    images = load_topic_images()

    # Dim overlay — covers full canvas, placed between rain and card
    dim_surf = pygame.Surface((W, H), pygame.SRCALPHA)
    dim_surf.fill((0, 0, 0, 140))

    hint_alpha = 255
    hint_dir = -1
    flash = 0
    flash_pos = (0, 0)
    flash_color = (255, 255, 255)

    running = True
    while running:
        clock.tick(FPS)

        # Map real mouse → logical game coords
        raw_mx, raw_my = pygame.mouse.get_pos()
        mx = raw_mx * W // SW
        my = raw_my * H // SH

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if selected:
                        selected = None
                    else:
                        running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Map click to logical coords
                lx = event.pos[0] * W // SW
                ly = event.pos[1] * H // SH
                if selected:
                    close_cx = CARD_X + CARD_W - 22
                    close_cy = CARD_Y + 16
                    if dist(lx, ly, close_cx, close_cy) <= 16:
                        selected = None
                    elif not (CARD_X <= lx <= CARD_X + CARD_W and CARD_Y <= ly <= CARD_Y + CARD_H):
                        selected = None
                else:
                    for topic in TOPICS:
                        tx, ty = topic["pos"]
                        if dist(lx, ly, tx, ty) <= BTN_R + 8:
                            selected = topic
                            flash = 18
                            flash_pos = (tx, ty)
                            flash_color = topic["accent"]
                            break

        rain.update()

        hint_alpha += hint_dir * 2
        if hint_alpha <= 70:
            hint_dir = 1
        elif hint_alpha >= 255:
            hint_dir = -1
        if flash > 0:
            flash -= 1

        # ── Draw to logical canvas ─────────────────────────────────────────────
        screen.fill(DARK_BG)

        # Rain always drawn at full brightness first (visible everywhere)
        rain.draw(screen, dimmed=False)

        if selected:
            # Dim overlay on top of rain — rain shows through (~45% visible)
            screen.blit(dim_surf, (0, 0))
            # Rain again at half-alpha ON TOP of dim, so words float vividly
            rain.draw(screen, dimmed=True)
            # Header
            draw_header(screen)
            # Card (semi-transparent background — rain visible inside too)
            draw_card(screen, selected, images)
            esc_s = F_HINT.render("Click outside or press ESC to close", True, MID_GRAY)
            screen.blit(esc_s, (W // 2 - esc_s.get_width() // 2, H - 30))
        else:
            draw_header(screen)
            for topic in TOPICS:
                hovered = dist(mx, my, *topic["pos"]) <= BTN_R + 8
                draw_button(screen, topic, hovered)
            if flash > 0:
                r = int((18 - flash) * 5)
                a = int(flash / 18 * 200)
                pygame.gfxdraw.aacircle(screen, flash_pos[0], flash_pos[1], r,
                                        (*flash_color, a))
            hint_s = F_HINT.render(
                "Click any topic to explore   •   Press ESC to quit", True, PALE_BLUE
            )
            hint_s.set_alpha(hint_alpha)
            screen.blit(hint_s, (W // 2 - hint_s.get_width() // 2, H - 30))

        # ── Scale logical canvas → real fullscreen ─────────────────────────────
        pygame.transform.smoothscale(screen, (SW, SH), real_screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
