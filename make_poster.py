"""Promo poster for the GoBull.ai waitlist quote post (make.fun bounty).

Creative: dark trading-terminal background, a rising green chart line with
candlesticks, a simple geometric bull head (horns + head), and the hook
"Trade. Get stock back." with the up-to-2% StockBack offer and the
waitlist address. 1600x900, sized for an X post image.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 900
BG = (7, 18, 14)
GREEN = (0, 220, 130)
GREEN_D = (0, 140, 85)
WHITE = (245, 250, 247)
GREY = (160, 180, 170)
GOLD = (255, 200, 60)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img, "RGBA")

# faint grid
for x in range(0, W, 80):
    d.line([(x, 0), (x, H)], fill=(255, 255, 255, 14), width=1)
for y in range(0, H, 80):
    d.line([(0, y), (W, y)], fill=(255, 255, 255, 14), width=1)

# candlesticks rising left-to-right behind the text
import random
random.seed(7)
x, price = 60, 700
for i in range(18):
    step = random.randint(18, 55)
    top, bot = price - step, price + random.randint(5, 30)
    col = GREEN if i % 4 else (220, 80, 80)
    d.line([(x + 16, top - 22), (x + 16, bot + 22)], fill=col + (110,), width=4)
    d.rectangle([x, top, x + 32, bot], fill=col + (110,))
    price -= step - 8
    x += 86

# rising chart line + arrow
pts = [(60, 760), (330, 660), (560, 700), (820, 520), (1080, 560), (1360, 330), (1520, 240)]
d.line(pts, fill=GREEN, width=10, joint="curve")
d.polygon([(1520, 240), (1452, 252), (1496, 312)], fill=GREEN)
for px, py in pts:
    d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=WHITE, outline=GREEN, width=5)

# geometric bull head, top-right
cx, cy = 1330, 210
d.arc([cx - 190, cy - 130, cx - 30, cy + 30], start=300, end=110, fill=GOLD, width=26)
d.arc([cx + 30, cy - 130, cx + 190, cy + 30], start=70, end=240, fill=GOLD, width=26)
d.polygon([(cx - 105, cy - 60), (cx + 105, cy - 60), (cx + 62, cy + 130), (cx - 62, cy + 130)], fill=GREEN_D)
d.ellipse([cx - 62, cy + 62, cx + 62, cy + 150], fill=(10, 60, 42))
d.ellipse([cx - 38, cy + 92, cx - 14, cy + 116], fill=WHITE)
d.ellipse([cx + 14, cy + 92, cx + 38, cy + 116], fill=WHITE)
d.ellipse([cx - 72, cy - 18, cx - 40, cy + 14], fill=WHITE)
d.ellipse([cx + 40, cy - 18, cx + 72, cy + 14], fill=WHITE)
d.ellipse([cx - 62, cy - 8, cx - 50, cy + 4], fill=BG)
d.ellipse([cx + 50, cy - 8, cx + 62, cy + 4], fill=BG)
d.ellipse([cx - 16, cy + 118, cx + 16, cy + 140], fill=GOLD)  # nose ring hint

F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(size):
    return ImageFont.truetype(F, size)

d.text((90, 110), "GoBull.ai", font=font(64), fill=GREEN)
d.text((90, 205), "Trade. Get", font=font(118), fill=WHITE)
d.text((90, 335), "stock back.", font=font(118), fill=GREEN)
d.text((94, 495), "Up to 2% StockBack on every trade", font=font(46), fill=WHITE)
d.text((94, 560), "Stocks · Crypto · Prediction markets — one account", font=font(36), fill=GREY)

# waitlist pill
d.rounded_rectangle([90, 660, 1010, 770], radius=55, fill=GREEN)
d.text((140, 690), "Join the waitlist → gobull.ai/waitlist", font=font(38), fill=(4, 30, 20))
d.text((94, 800), "Free Mystery Stock Box for early joiners", font=font(34), fill=GOLD)

img.save("gobull-poster.png")
print("saved gobull-poster.png", img.size)
