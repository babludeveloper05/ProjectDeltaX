"""
Project Delta — Systematic Void
UX Architecture Canvas
"""

from PIL import Image, ImageDraw, ImageFont
import math, colorsys

W, H = 3200, 4400
FONT_DIR = "/home/claude/canvas-fonts/"

def load(name, size):
    try:
        return ImageFont.truetype(FONT_DIR + name, size)
    except:
        return ImageFont.load_default()

# Fonts
f_head   = load("BricolageGrotesque-Bold.ttf",   96)
f_sub    = load("BricolageGrotesque-Regular.ttf", 36)
f_label  = load("JetBrainsMono-Regular.ttf",       24)
f_label_b= load("JetBrainsMono-Bold.ttf",          24)
f_micro  = load("JetBrainsMono-Regular.ttf",       18)
f_tab    = load("InstrumentSans-Bold.ttf",          28)
f_tab_sm = load("InstrumentSans-Regular.ttf",       22)
f_system = load("GeistMono-Regular.ttf",            20)
f_system_b=load("GeistMono-Bold.ttf",              20)
f_num    = load("BigShoulders-Bold.ttf",           180)
f_title  = load("WorkSans-Bold.ttf",               52)

# Color palette (dark charcoal + amber + cream)
BG       = (26,  24,  23)     # ~oklch(0.16 0 60)
SURFACE  = (38,  35,  33)     # card surface
SURFACE2 = (48,  45,  42)     # card hover
BORDER   = (255,255,255, 18)  # rgba border
AMBER    = (210,175, 110)     # primary amber
AMBER_DIM= (140,115,  72)
CREAM    = (245,240,232)
MUTED    = (120,115,108)
MUTED2   = (80,  76,  70)
WHITE    = (255,255,255)
PHYSICS  = (200,175,130)      # warm amber
CHEM     = (140,185,155)      # sage
MATH     = (175,155,210)      # muted purple

img  = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(img, "RGBA")

# ─── helpers ──────────────────────────────────────────────────────────────────

def box(x,y,w,h, fill=SURFACE, radius=18, border=True, alpha=255):
    c = fill if len(fill)==3 else fill[:3]
    for i in range(3):
        draw.rounded_rectangle([x+i,y+i,x+w-i,y+h-i], radius=radius-i,
                                outline=(255,255,255,max(0,22-i*8)))
    draw.rounded_rectangle([x,y,x+w,y+h], radius=radius, fill=c)
    if border:
        draw.rounded_rectangle([x,y,x+w,y+h], radius=radius,
                                outline=(255,255,255,16))

def txt(text, x, y, font, fill=CREAM, anchor="lt"):
    draw.text((x,y), text, font=font, fill=fill, anchor=anchor)

def dot(x, y, r, fill=AMBER):
    draw.ellipse([x-r,y-r,x+r,y+r], fill=fill)

def line(x1,y1,x2,y2, fill=(255,255,255,28), width=1):
    draw.line([x1,y1,x2,y2], fill=fill, width=width)

def pill(x,y,w,h, fill, text, font, text_color=BG):
    draw.rounded_rectangle([x,y,x+w,y+h], radius=h//2, fill=fill)
    txt(text, x+w//2, y+h//2, font, fill=text_color, anchor="mm")

def arrow(x1,y1, x2,y2, color=(255,255,255,35), width=1):
    draw.line([x1,y1,x2,y2], fill=color, width=width)
    # arrowhead
    angle = math.atan2(y2-y1, x2-x1)
    size = 10
    for da in [0.5, -0.5]:
        ax = x2 - size*math.cos(angle+da)
        ay = y2 - size*math.sin(angle+da)
        draw.line([x2,y2,int(ax),int(ay)], fill=color, width=width)

def grid_lines():
    """Subtle background grid"""
    step = 80
    for gx in range(0, W, step):
        draw.line([gx,0,gx,H], fill=(255,255,255,4), width=1)
    for gy in range(0, H, step):
        draw.line([0,gy,W,gy], fill=(255,255,255,4), width=1)

def gradient_rect(x,y,w,h, c1, c2, vertical=True):
    """Vertical gradient via thin strips"""
    steps = h if vertical else w
    for i in range(steps):
        t = i/steps
        r = int(c1[0]*(1-t) + c2[0]*t)
        g = int(c1[1]*(1-t) + c2[1]*t)
        b = int(c1[2]*(1-t) + c2[2]*t)
        if vertical:
            draw.line([x,y+i,x+w,y+i], fill=(r,g,b))
        else:
            draw.line([x+i,y,x+i,y+h], fill=(r,g,b))

# ─── RENDER ───────────────────────────────────────────────────────────────────

grid_lines()

# ── ambient aurora glow at top
for i in range(300):
    t = i/300
    alpha = int(28*(1-t))
    r = int(W*0.45)
    draw.ellipse([W//2-r, -80-i, W//2+r, 220-i],
                 fill=(AMBER[0],AMBER[1],AMBER[2], alpha))

# ═══════════════════════════════════════════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════════════════════════════════════════
MARGIN = 120

# Triangle logo mark
tri_cx, tri_cy, tri_r = MARGIN, 160, 36
pts = []
for i in range(3):
    a = math.radians(-90 + 120*i)
    pts.append((tri_cx + tri_r*math.cos(a), tri_cy + tri_r*math.sin(a)))
draw.polygon(pts, fill=AMBER)

txt("PROJECT DELTA", MARGIN+60, 120, f_head, fill=CREAM)
txt("Monochrome · Learning OS · UX Architecture", MARGIN+62, 224, f_sub, fill=MUTED)

# version tag
pill(W-MARGIN-200, 130, 200, 44, SURFACE2, "Next.js 15  /  v0.1", f_label, MUTED)

# header rule
draw.line([MARGIN, 285, W-MARGIN, 285], fill=(255,255,255,22), width=1)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 1 — SHELL LAYERS (z-stack diagram)
# ═══════════════════════════════════════════════════════════════════════════════
Y1 = 320

txt("01  SHELL ARCHITECTURE", MARGIN, Y1, f_title, fill=AMBER)
draw.line([MARGIN, Y1+64, MARGIN+600, Y1+64], fill=(AMBER[0],AMBER[1],AMBER[2],60), width=1)

# Shell layer cards (stacked, offset)
LAYERS = [
    ("z-50  TopNav",       "fixed 64px · logo | pill nav | ⌘K | Bell | Avatar",  AMBER),
    ("z-40  LiveTicker",   "32px marquee · exam countdown · live session pulse",   PHYSICS),
    ("z-40  3D Container", "perspective: 1200px · top-24 · AnimatePresence",       CHEM),
    ("z-40  <main>",       "overflow-y-auto · scroll-thin · active page renders here", MUTED),
    ("z-50  Spotlight",    "⌘K overlay · cmdk · fuzzy search all content + nav",   MATH),
    ("-z-10  Ambient",     "radial-gradient aurora · grain texture ::before",       MUTED2),
]

lx, ly = MARGIN, Y1 + 90
for i, (name, desc, accent) in enumerate(LAYERS):
    ox = i * 14
    oy = i * 72
    bx, by = lx+ox, ly+oy
    bw, bh = 1100, 58
    box(bx, by, bw, bh, fill=SURFACE, radius=10)
    # accent bar left
    draw.rounded_rectangle([bx,by,bx+4,by+bh], radius=2, fill=accent)
    txt(name,  bx+24,  by+bh//2, f_label_b, fill=CREAM, anchor="lm")
    txt(desc,  bx+290, by+bh//2, f_label,   fill=MUTED, anchor="lm")

# State layer box
sx, sy, sw, sh = MARGIN+1200, Y1+90, 820, 490
box(sx, sy, sw, sh, fill=SURFACE, radius=16)
draw.rounded_rectangle([sx,sy,sx+sw,sy+4], radius=2, fill=AMBER)
txt("ZUSTAND STATE STORE", sx+28, sy+28, f_label_b, fill=AMBER)
txt("client-only · no persistence · resets on refresh", sx+28, sy+60, f_micro, fill=MUTED)

state_items = [
    ("Navigation",   "activeTab · direction · cycleTab()"),
    ("Profile",      "name · handle · bio · exam · avatarColor"),
    ("Widgets",      "bento positions {id,x,y,w,h,z}"),
    ("DoubtThreads", "threads[] · messages[] · activeDoubtId"),
    ("Notes",        "notes[] · activeNoteId · CRUD actions"),
    ("QuizAttempts", "attempts[] · streak · xp · addXp()"),
    ("UI",           "theme · enabledTabs · spotlightOpen"),
    ("Onboarding",   "onboarded: boolean"),
]
for i, (k,v) in enumerate(state_items):
    iy = sy + 100 + i*48
    draw.rounded_rectangle([sx+20,iy,sx+sw-20,iy+38], radius=6, fill=SURFACE2)
    txt(k+":", sx+36, iy+19, f_system_b, fill=CREAM, anchor="lm")
    txt(v,     sx+170,iy+19, f_system,   fill=MUTED, anchor="lm")

# Arrow from shell to state
arrow(MARGIN+1100+6*14, Y1+90+3*72+29, sx, sy+sh//2, color=(AMBER[0],AMBER[1],AMBER[2],50), width=2)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 2 — PAGE MAP (12 pages grid)
# ═══════════════════════════════════════════════════════════════════════════════
Y2 = Y1 + 620

txt("02  PAGE MAP", MARGIN, Y2, f_title, fill=AMBER)
draw.line([MARGIN, Y2+64, MARGIN+400, Y2+64], fill=(AMBER[0],AMBER[1],AMBER[2],60), width=1)

PAGES = [
    # (id, label, glyph, color, key features...)
    ("home",         "Home",         "⌂", AMBER,
     ["Bento widgets ×8", "Streak / XP", "Today plan", "Quick actions"]),
    ("syllabus",     "Syllabus",     "◈", PHYSICS,
     ["Accordion subjects", "Topic checklist", "Focus CTA", "Live progress"]),
    ("library",      "Library",      "▣", CHEM,
     ["Video grid", "Subject filter", "Watch progress", "Dialog player"]),
    ("live",         "Live",         "◉", (220,90,90),
     ["Live now banner", "Mock chat", "Bell reminders", "Past replays"]),
    ("notes",        "Notes",        "◧", PHYSICS,
     ["Two-pane split", "Markdown editor", "Pin / tag / search", "Sheet mobile"]),
    ("doubts",       "Doubts AI",    "⊕", CHEM,
     ["Thread list", "AI chat", "ReactMarkdown", "POST /api/doubts/ask"]),
    ("tests",        "Tests",        "▷", MATH,
     ["Quiz list", "MCQ + timer", "Result review", "XP award"]),
    ("analytics",    "Analytics",    "∿", PHYSICS,
     ["Heatmap", "XP line chart", "Radar weakness", "Pie subject dist."]),
    ("leaderboard",  "Leaderboard",  "△", (210,180,110),
     ["Podium 1/2/3", "Rank table", "Δ arrows", "Season filter"]),
    ("achievements", "Achievements", "✦", MATH,
     ["Rarity tiers", "Unlock progress", "Legendary filter", "Completion %"]),
    ("profile",      "Profile",      "◎", PHYSICS,
     ["Edit form", "Avatar picker", "Stats summary", "Leaderboard rank"]),
    ("settings",     "Settings",     "⊙", MUTED,
     ["Theme toggle", "Nav customizer", "Tab guards", "Destructive AlertDialog"]),
]

COLS = 4
CARD_W = 680
CARD_H = 230
GAP_X  = 36
GAP_Y  = 28
px0 = MARGIN
py0 = Y2 + 90

for i, (pid, label, glyph, color, features) in enumerate(PAGES):
    col = i % COLS
    row = i // COLS
    cx = px0 + col * (CARD_W + GAP_X)
    cy = py0 + row * (CARD_H + GAP_Y)

    box(cx, cy, CARD_W, CARD_H, fill=SURFACE, radius=14)
    # left accent strip
    draw.rounded_rectangle([cx,cy,cx+5,cy+CARD_H], radius=3, fill=color)

    # Number
    num_str = f"{i+1:02d}"
    txt(num_str, cx+CARD_W-36, cy+CARD_H-24, f_label, fill=(color[0],color[1],color[2]), anchor="rb")

    # Glyph circle
    gc_x, gc_y = cx+38, cy+38
    draw.ellipse([gc_x-22,gc_y-22,gc_x+22,gc_y+22],
                 fill=(color[0],color[1],color[2],35))
    txt(glyph, gc_x, gc_y, f_tab, fill=color, anchor="mm")

    # Label
    txt(label, cx+76, cy+22, f_tab, fill=CREAM)

    # pill tag
    pill(cx+76, cy+64, 110, 26, (color[0],color[1],color[2],40),
         pid, f_micro, color)

    # Feature list
    for j, feat in enumerate(features):
        fy = cy+104 + j*28
        dot(cx+32, fy+8, 3, fill=(color[0],color[1],color[2]))
        txt(feat, cx+50, fy, f_micro, fill=MUTED)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 3 — API + DATA FLOW
# ═══════════════════════════════════════════════════════════════════════════════
Y3 = py0 + 3*(CARD_H+GAP_Y) + CARD_H + 80

txt("03  DATA FLOW", MARGIN, Y3, f_title, fill=AMBER)
draw.line([MARGIN, Y3+64, MARGIN+400, Y3+64], fill=(AMBER[0],AMBER[1],AMBER[2],60), width=1)

# Flow diagram boxes
nodes = [
    (MARGIN,          Y3+100, 340, 90, "Browser (Zustand)",   "Client-side state\nNo persistence",  CREAM,   SURFACE),
    (MARGIN+500,      Y3+100, 340, 90, "seed-data.ts",         "Subjects / Videos\nQuizzes / Leaderboard", PHYSICS, SURFACE),
    (MARGIN+1000,     Y3+100, 340, 90, "POST /api/doubts/ask", "ZAI SDK → LLM\nmaxDuration: 60s",  CHEM,    SURFACE),
    (MARGIN+1500,     Y3+100, 340, 90, "ZAI Model",            "JEE tutor prompt\nMarkdown response", MATH,    SURFACE),
    (MARGIN+2000,     Y3+100, 340, 90, "lib/db.ts",            "Placeholder\nRxDB · SQLite-WASM",  MUTED,   SURFACE2),
]
for bx, by, bw, bh, title, desc, accent, bg in nodes:
    box(bx, by, bw, bh, fill=bg, radius=12)
    draw.rounded_rectangle([bx,by,bx+bw,by+4], radius=2, fill=accent)
    txt(title, bx+20, by+22, f_label_b, fill=accent)
    for k,line_ in enumerate(desc.split("\n")):
        txt(line_, bx+20, by+54+k*22, f_micro, fill=MUTED)

# Arrows between flow nodes
for i in range(len(nodes)-1):
    bx,by,bw,bh = nodes[i][:4]
    nbx = nodes[i+1][0]
    col = nodes[i][6]
    if i < len(nodes)-2:
        arrow(bx+bw+4, by+bh//2, nbx-4, by+bh//2,
              color=(col[0],col[1],col[2],80), width=2)
    else:
        # Dashed for unimplemented
        for seg in range(0, nbx-bx-bw-8, 20):
            sx_ = bx+bw+seg
            draw.line([sx_,by+bh//2, min(sx_+12,nbx-4),by+bh//2],
                      fill=(MUTED[0],MUTED[1],MUTED[2],60), width=2)

# Label annotations
flow_notes = [
    (MARGIN+340+80,     Y3+160, "reads"),
    (MARGIN+840+80,     Y3+160, "fetch"),
    (MARGIN+1340+80,    Y3+160, "calls"),
    (MARGIN+1840+80,    Y3+160, "future"),
]
for fx,fy,flabel in flow_notes:
    txt(flabel, fx, fy, f_micro, fill=MUTED2, anchor="mm")

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 4 — UX COPY AUDIT
# ═══════════════════════════════════════════════════════════════════════════════
Y4 = Y3 + 270

txt("04  UX COPY AUDIT", MARGIN, Y4, f_title, fill=AMBER)
draw.line([MARGIN, Y4+64, MARGIN+500, Y4+64], fill=(AMBER[0],AMBER[1],AMBER[2],60), width=1)

COPY_ITEMS = [
    # (location, current, recommended, type)
    ("TopNav",     '"Ranks"',                '"Leaderboard"',              "label",   AMBER),
    ("TopNav",     '"Wins"',                 '"Achievements"',             "label",   AMBER),
    ("Home",       '"Focus →"',              '"Start next topic →"',       "cta",     CHEM),
    ("Tests",      '"Start"',               '"Start Quiz"',                "cta",     CHEM),
    ("Tests",      '"Done"',               '"Back to Tests"',              "cta",     CHEM),
    ("Doubts",     '"+ New"',              '"+ New Doubt"',                "cta",     CHEM),
    ("Notes",      '"No notes yet. Start…"','"…Tap + New Note to begin."',"empty",  PHYSICS),
    ("Doubts",     '"No doubts yet…"',      '"Ask your AI tutor…"',        "empty",  PHYSICS),
    ("Boot",       '(spinner only)',         '"Loading your space…"',      "loading", MUTED),
    ("API error",  '"Doubt solver failed"',  '"Couldn\'t reach tutor…"',   "error",   (200,100,80)),
    ("AI pending", '(spinner)',             '"Thinking through this…"',    "loading", MATH),
    ("Video",      '(iframe blank)',         '"Preview coming soon"',       "empty",  PHYSICS),
]

ci_cols = 2
ci_w = (W - 2*MARGIN - 40) // ci_cols
ci_h = 60

for i, (loc, cur, rec, kind, accent) in enumerate(COPY_ITEMS):
    col = i % ci_cols
    row = i // ci_cols
    cix = MARGIN + col*(ci_w+40)
    ciy = Y4+90 + row*(ci_h+10)

    box(cix, ciy, ci_w, ci_h, fill=SURFACE, radius=8)
    draw.rounded_rectangle([cix,ciy,cix+4,ciy+ci_h], radius=2, fill=accent)

    # kind badge
    kind_colors = {"label":(180,150,100),"cta":CHEM,"empty":PHYSICS,
                   "loading":MATH,"error":(200,100,80)}
    kc = kind_colors.get(kind, MUTED)
    pill(cix+14, ciy+(ci_h-22)//2, 80, 22, (kc[0],kc[1],kc[2],45), kind, f_micro, kc)

    txt(f"[{loc}]", cix+106, ciy+14, f_micro, fill=MUTED2)
    txt(cur,        cix+106, ciy+34, f_micro, fill=(180,160,140))

    # arrow →
    txt("→", cix+ci_w//2-20, ciy+ci_h//2, f_label, fill=AMBER, anchor="mm")

    txt(rec, cix+ci_w//2+20, ciy+ci_h//2, f_micro, fill=CREAM, anchor="lm")

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 5 — MOTION & DESIGN TOKENS
# ═══════════════════════════════════════════════════════════════════════════════
Y5 = Y4 + 90 + (len(COPY_ITEMS)//ci_cols + 1)*(ci_h+10) + 50

txt("05  DESIGN TOKENS + MOTION", MARGIN, Y5, f_title, fill=AMBER)
draw.line([MARGIN, Y5+64, MARGIN+700, Y5+64], fill=(AMBER[0],AMBER[1],AMBER[2],60), width=1)

# Color swatches
SWATCHES = [
    (BG,       "Background",    "oklch(0.16 0 60)"),
    (SURFACE,  "Surface",       "oklch(0.20 0 60)"),
    (AMBER,    "Primary",       "oklch(0.78 0 65)"),
    (CREAM,    "Foreground",    "oklch(0.96 0 60)"),
    (PHYSICS,  "Physics",       "oklch(0.78 0 65)"),
    (CHEM,     "Chemistry",     "oklch(0.72 0 160)"),
    (MATH,     "Math",          "oklch(0.80 0 300)"),
    (MUTED,    "Muted",         "oklch(0.70 0 60)"),
]
sw_x0, sw_y0 = MARGIN, Y5+90
sw_w, sw_h = 180, 80
sw_gap = 20
for i, (color, name, code) in enumerate(SWATCHES):
    sx = sw_x0 + i*(sw_w+sw_gap)
    sy = sw_y0
    draw.rounded_rectangle([sx,sy,sx+sw_w,sy+sw_h], radius=10, fill=color)
    # label
    bg_lum = (color[0]*0.299 + color[1]*0.587 + color[2]*0.114) / 255
    tc = BG if bg_lum > 0.5 else CREAM
    txt(name, sx+sw_w//2, sy+sw_h//2-10, f_micro, fill=tc, anchor="mm")
    txt(code, sx+sw_w//2, sy+sw_h//2+10, f_micro, fill=(tc[0],tc[1],tc[2],150), anchor="mm")

# Motion tokens
mt_x, mt_y = MARGIN, Y5+210
MOTIONS = [
    ("Page transition",  "3D sweep · z:-180 → 0 → -180 · 420ms · cubic(0.22,1,0.36,1)"),
    ("Nav pill spring",  "spring · stiffness:380 · damping:32 · mass:0.9"),
    ("Stagger children", "0.045s delay between children · 0.04s delayChildren"),
    ("Card hover",       "translateY(-2px) · border-primary/30 · 300ms"),
    ("Live pulse",       "scaleY + opacity · 1.4s · ease-in-out · infinite"),
    ("Button active",    "scale(0.95) · brightness(1.1) on hover"),
    ("Scroll progress",  "spring scaleX · stiffness:200 · damping:40"),
    ("Page parallax",    "bgScrollY: 0→60px mapped to scrollProgress 0→1"),
]
for i, (mname, mval) in enumerate(MOTIONS):
    col = i % 2
    row = i // 2
    mx = mt_x + col*(1550)
    my = mt_y + row*48
    box(mx, my, 1480, 40, fill=SURFACE, radius=8)
    draw.rounded_rectangle([mx,my,mx+4,my+40], radius=2, fill=AMBER)
    txt(mname+":", mx+20, my+20, f_system_b, fill=AMBER, anchor="lm")
    txt(mval,      mx+280,my+20, f_system,   fill=MUTED, anchor="lm")

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 6 — GAPS + RECOMMENDATIONS
# ═══════════════════════════════════════════════════════════════════════════════
Y6 = Y5 + 440

txt("06  GAPS + NEXT", MARGIN, Y6, f_title, fill=AMBER)
draw.line([MARGIN, Y6+64, MARGIN+500, Y6+64], fill=(AMBER[0],AMBER[1],AMBER[2],60), width=1)

GAPS = [
    ("Critical", "No state persistence — all data resets on refresh",           "Migrate Zustand → RxDB / localStorage adapter",          (200,100,80)),
    ("Critical", "Doubt API is not streamed (60s wait)",                        "Use ReadableStream / AI SDK `streamText`",                (200,100,80)),
    ("High",     "Video player is a blank iframe placeholder",                  "Integrate a real player (YouTube / HLS)",                 PHYSICS),
    ("High",     "Topic done-state not stored in global Zustand",               "Move topic toggles into store.topicState map",           PHYSICS),
    ("High",     "No flashcard / active recall feature",                        "Add 'Quiz me on this note' from Notes → Tests",          PHYSICS),
    ("Medium",   "Widget drag-to-reorder implemented in store but no DnD UI",   "Add @dnd-kit/core handler to Home bento grid",           CHEM),
    ("Medium",   "Analytics charts don't reflect actual usage",                 "Wire charts to real Zustand events (quiz, XP, study)",   CHEM),
    ("Medium",   "Season filter on Leaderboard is cosmetic (data unchanged)",   "Simulate season bucketing from createdAt timestamps",    CHEM),
    ("Low",      "Achievement unlock triggers no in-app notification",          "Toast + badge flash when XP milestones cross thresholds",MATH),
    ("Low",      "Notes editor is plain <textarea>",                            "Swap for CodeMirror 6 or TipTap with LaTeX support",     MATH),
    ("Low",      "No Page Visibility API — quiz timer runs in background",      "Pause timer on visibilitychange = 'hidden'",             MUTED),
]

gap_col_w = (W-2*MARGIN-20) // 2
for i, (sev, gap, fix, color) in enumerate(GAPS):
    col = i % 2
    row = i // 2
    gx = MARGIN + col*(gap_col_w+20)
    gy = Y6+90 + row*70
    box(gx, gy, gap_col_w, 60, fill=SURFACE, radius=8)
    draw.rounded_rectangle([gx,gy,gx+4,gy+60], radius=2, fill=color)
    sev_cols = {"Critical":(200,100,80),"High":PHYSICS,"Medium":CHEM,"Low":MATH}
    sc = sev_cols.get(sev, MUTED)
    pill(gx+14, gy+10, 100, 20, (sc[0],sc[1],sc[2],50), sev, f_micro, sc)
    txt(gap, gx+14, gy+36, f_micro, fill=(180,165,148))
    txt("→ "+fix, gx+14, gy+50, f_micro, fill=MUTED2)

# ═══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════════════════════════
YF = H - 100
draw.line([MARGIN, YF, W-MARGIN, YF], fill=(255,255,255,12), width=1)
txt("PROJECT DELTA · SYSTEMATIC VOID · UX CARTOGRAPHY",
    W//2, YF+40, f_micro, fill=MUTED2, anchor="mm")
txt("canvas-design  /  engineering:system-design  /  learn  /  design:ux-copy",
    W//2, YF+64, f_micro, fill=(MUTED2[0],MUTED2[1],MUTED2[2],140), anchor="mm")

# ─── save ─────────────────────────────────────────────────────────────────────
out = "/mnt/user-data/outputs/delta-ux-canvas.png"
img.save(out, "PNG", optimize=True)
print("Saved →", out)
print("Size:", img.size)
