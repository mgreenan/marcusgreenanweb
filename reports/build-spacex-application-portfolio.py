"""Build Marcus Greenan's concise, evidence-led application portfolio."""

from pathlib import Path
from PIL import Image
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output/pdf/Marcus_Greenan_SpaceX_Engineering_Portfolio.pdf"
W, H = 960, 540

NAVY = colors.HexColor("#101820")
INK = colors.HexColor("#15232e")
MUTED = colors.HexColor("#56636d")
RULE = colors.HexColor("#d8dde0")
PAPER = colors.HexColor("#f7f8f7")
ORANGE = colors.HexColor("#df6137")
BLUE = colors.HexColor("#2a6a88")
WHITE = colors.white

FONT_DIR = Path("/System/Library/Fonts/Supplemental")
pdfmetrics.registerFont(TTFont("Body", str(FONT_DIR / "Arial.ttf")))
pdfmetrics.registerFont(TTFont("BodyBold", str(FONT_DIR / "Arial Bold.ttf")))
pdfmetrics.registerFont(TTFont("Display", str(FONT_DIR / "Arial Narrow.ttf")))
pdfmetrics.registerFont(TTFont("DisplayBold", str(FONT_DIR / "Arial Narrow Bold.ttf")))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="BodyBold")


def paragraph(c, text, x, top, width, size=12, leading=17, color=INK, bold=False):
    style = ParagraphStyle(
        "p",
        fontName="BodyBold" if bold else "Body",
        fontSize=size,
        leading=leading,
        textColor=color,
        spaceAfter=0,
    )
    p = Paragraph(text, style)
    _, height = p.wrap(width, H)
    p.drawOn(c, x, top - height)
    return top - height


def label(c, text, x, y, color=MUTED, size=9):
    c.setFillColor(color)
    c.setFont("BodyBold", size)
    c.drawString(x, y, text.upper())


def title(c, text, x, y, size=32, color=INK):
    c.setFillColor(color)
    c.setFont("DisplayBold", size)
    c.drawString(x, y, text)


def line(c, x1, y1, x2, y2, color=RULE, width=0.8):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x1, y1, x2, y2)


def image_contain(c, path, x, y, w, h, mask="auto"):
    im = Image.open(path)
    iw, ih = im.size
    scale = min(w / iw, h / ih)
    dw, dh = iw * scale, ih * scale
    c.drawImage(ImageReader(im), x + (w - dw) / 2, y + (h - dh) / 2, dw, dh, mask=mask)


def image_cover(c, path, x, y, w, h, focus=(0.5, 0.5)):
    im = Image.open(path).convert("RGB")
    iw, ih = im.size
    target = w / h
    if iw / ih > target:
        crop_w = int(ih * target)
        left = int((iw - crop_w) * focus[0])
        im = im.crop((left, 0, left + crop_w, ih))
    else:
        crop_h = int(iw / target)
        top = int((ih - crop_h) * focus[1])
        im = im.crop((0, top, iw, top + crop_h))
    c.drawImage(ImageReader(im), x, y, w, h)


def base(c, n, section):
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    label(c, "MARCUS GREENAN  /  ENGINEERING PORTFOLIO", 48, 504, INK, 8)
    label(c, section, 715, 504, BLUE, 8)
    line(c, 48, 492, 912, 492, INK, 1)
    line(c, 48, 36, 912, 36, RULE)
    label(c, "MARCUSGREENAN.COM  •  MGREENAN@UCSD.EDU", 48, 20, MUTED, 7.5)
    c.setFillColor(MUTED)
    c.setFont("Body", 8)
    c.drawRightString(912, 20, f"{n:02d} / 06")
    c.linkURL("https://www.marcusgreenan.com", (48, 14, 254, 31), relative=0)


def metric(c, x, y, value, description, width=190):
    c.setFillColor(ORANGE)
    c.setFont("DisplayBold", 26)
    c.drawString(x, y, value)
    line(c, x, y - 9, x + width, y - 9, RULE)
    paragraph(c, description, x, y - 19, width, 9.5, 12, MUTED)


def page_cover(c):
    c.setFillColor(NAVY)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(ORANGE)
    c.rect(48, 465, 42, 4, fill=1, stroke=0)
    label(c, "UC SAN DIEGO  /  MECHANICAL ENGINEERING", 48, 438, WHITE, 10)
    title(c, "Marcus Greenan", 48, 343, 63, WHITE)
    title(c, "Selected engineering work", 50, 293, 34, WHITE)
    paragraph(
        c,
        "Aerospace structures, autonomous robotics, and experimental hardware. "
        "My work moves between CAD, physical integration, sensing, and the test data that changes the next build.",
        50, 260, 535, 14, 21, colors.HexColor("#c5d0d6"),
    )
    line(c, 50, 171, 910, 171, colors.HexColor("#45525a"))
    for x, num, name in [
        (50, "01", "PROJECT DAEDALUS"),
        (274, "02", "MAE 148 ROBOT"),
        (498, "03", "ROBOTICS RESEARCH"),
        (722, "04", "MACHINE SHOP"),
    ]:
        label(c, num, x, 141, ORANGE, 11)
        label(c, name, x, 113, WHITE, 9)
    paragraph(
        c,
        "B.S. Mechanical Engineering, June 2027  |  B.S./M.S. admitted, Controls &amp; Mechatronics  |  GPA 3.61",
        50, 74, 850, 10, 14, colors.HexColor("#c5d0d6"),
    )
    label(c, "MGREENAN@UCSD.EDU    •    MARCUSGREENAN.COM", 50, 28, WHITE, 8)
    c.linkURL("https://www.marcusgreenan.com", (214, 18, 367, 42), relative=0)
    c.showPage()


def page_daedalus(c):
    base(c, 2, "01  /  AEROSPACE STRUCTURES")
    label(c, "UCSD ROCKET PROPULSION LAB  •  STRUCTURES LEAD  •  OCT 2024-JUN 2025", 48, 465, BLUE)
    title(c, "Project Daedalus", 48, 419, 42)
    paragraph(
        c,
        "I led structural design for a 25-inch subscale rocket. The work covered the nose and airframe interface, "
        "fin-can integration, recovery load path, and fit checks as the avionics and propulsion packages changed.",
        48, 398, 525, 12, 17,
    )
    label(c, "DESIGN DECISIONS", 48, 321, ORANGE)
    paragraph(
        c,
        "A lighter nose helped mass but moved the center of gravity. The friction-fit shoulder had to retain the nose "
        "and still separate under motor ejection. Recovery and avionics hardware competed for the same tube space.",
        48, 305, 515, 11.5, 17,
    )
    label(c, "VALIDATION BOUNDARY", 48, 222, ORANGE)
    paragraph(
        c,
        "OpenRocket predicted performance; SolidWorks FEA was an early design check. The vehicle was built and "
        "ground-tested, but it did not fly. I do not treat those simulations as flight qualification.",
        48, 206, 515, 11.5, 17,
    )
    line(c, 48, 130, 568, 130, RULE)
    metric(c, 48, 91, "4,086 ft", "Simulated apogee in OpenRocket", 154)
    metric(c, 230, 91, "1.23 cal", "Modeled static margin", 154)
    metric(c, 412, 91, "25 in", "Subscale vehicle length", 154)
    c.setFillColor(colors.HexColor("#e8ecec"))
    c.roundRect(615, 67, 297, 385, 10, fill=1, stroke=0)
    image_contain(c, ROOT / "public/projects/rpl-daedalus/rocket-cutout.png", 640, 77, 247, 364)
    c.showPage()


def page_eyelet(c):
    base(c, 3, "01  /  STRUCTURAL EVIDENCE")
    label(c, "FROM THE DAEDALUS DESIGN REVIEW SLIDES", 48, 466, BLUE)
    label(c, "VIEW FULL DESIGN REVIEW  >", 758, 466, BLUE, 7.5)
    c.linkURL(
        "https://www.marcusgreenan.com/documents/daedalus-spacex-portfolio.pdf",
        (752, 457, 912, 478), relative=0,
    )
    title(c, "Recovery eyelet / compare, then test", 48, 424, 35)
    paragraph(
        c,
        "I changed the eyelet to a wider, smoother profile and compared it with the original under the same "
        "idealized 275 N bearing load. The study used isotropic ABS and a fixed root; it was a geometry comparison, not hardware qualification.",
        48, 408, 830, 11.5, 16,
    )
    label(c, "ORIGINAL GEOMETRY", 48, 340, MUTED, 8.5)
    label(c, "WIDER ROUNDED PROFILE", 490, 340, MUTED, 8.5)
    c.setFillColor(WHITE)
    c.roundRect(48, 153, 418, 175, 6, fill=1, stroke=0)
    c.roundRect(490, 153, 422, 175, 6, fill=1, stroke=0)
    image_contain(c, ROOT / "public/projects/rpl-daedalus/fea-original-bearing.png", 58, 163, 398, 155)
    image_contain(c, ROOT / "public/projects/rpl-daedalus/fea-improved-bearing.png", 500, 163, 402, 155)
    metric(c, 48, 111, "23.5%", "Lower modeled peak stress", 245)
    metric(c, 330, 111, "20.3%", "Lower modeled displacement", 245)
    paragraph(
        c,
        "Mesh refinement from 0.80 to 0.65 mm changed peak stress by about 1.6%. Pin contact, print variability, and "
        "the actual ejection event still need physical testing.",
        610, 117, 295, 9.5, 13, MUTED,
    )
    c.showPage()


def page_robot(c):
    base(c, 4, "02  /  MOBILE ROBOTICS")
    label(c, "MAE 148  •  MECHANICAL LEAD  •  JAN-MAR 2026", 48, 465, BLUE)
    title(c, "Autonomous trash collection robot", 48, 425, 35)
    c.setFillColor(colors.HexColor("#e8ecec"))
    c.roundRect(48, 73, 399, 335, 10, fill=1, stroke=0)
    image_contain(c, ROOT / "public/images/mae148-finished-robot-cutout.png", 58, 77, 379, 325)
    label(c, "FINISHED MOBILE PLATFORM", 60, 81, MUTED, 8)
    paragraph(
        c,
        "On an eight-member team, I led mechanical integration of the mobile base, sensor mounts, collection hardware, "
        "and five-axis arm. The challenge was getting sensing, control, and reach to agree on the real vehicle.",
        480, 397, 430, 11.5, 17,
    )
    label(c, "CONTROL PATH", 480, 326, ORANGE)
    for y, n, text in [
        (294, "01", "OAK-D vision detects and centers the target."),
        (251, "02", "LD19 LiDAR estimates final standoff distance."),
        (208, "03", "ROS2 velocity control positions the base for pickup."),
        (165, "04", "Arm hardware completes the collection sequence."),
    ]:
        c.setFillColor(ORANGE)
        c.setFont("DisplayBold", 19)
        c.drawString(480, y, n)
        paragraph(c, text, 518, y + 7, 390, 10.5, 15)
    line(c, 480, 137, 912, 137, RULE)
    paragraph(
        c,
        "My Python LiDAR pipeline used a ±20° field of view with filtering and clustering. Iterative testing "
        "improved system repeatability from approximately 40% to 75%.",
        480, 124, 425, 10, 14,
    )
    c.showPage()


def page_research(c):
    base(c, 5, "03  /  RESEARCH SYSTEMS")
    label(c, "UCSD MULTI-AGENT ROBOTICS LAB  •  OCT 2025-PRESENT", 48, 465, BLUE)
    title(c, "Control methods on actual platforms", 48, 425, 35)
    c.setFillColor(colors.HexColor("#e8ecec"))
    c.roundRect(48, 199, 316, 201, 10, fill=1, stroke=0)
    image_contain(c, ROOT / "public/images/muro-crazyflie-cutout.png", 63, 207, 286, 185)
    label(c, "MULTI-AGENT ROBOTICS  /  MURO", 397, 390, ORANGE)
    paragraph(
        c,
        "I investigate Voronoi and centroid-based coverage with TurtleBot3 platforms. For aerial coordination, "
        "I implemented cyclic-pursuit control for four Crazyflies in Webots and tested coordination on two physical drones.",
        397, 374, 505, 11.5, 17,
    )
    paragraph(
        c,
        "The useful work is comparing simulation with hardware: tuning gains, logging runs, and isolating the "
        "differences caused by sensing and actuation rather than assuming the model is the system.",
        397, 277, 505, 10.5, 15, MUTED,
    )
    line(c, 48, 181, 912, 181, RULE)
    label(c, "UCSD GRAVISH LAB  /  APR 2026-PRESENT", 48, 158, ORANGE)
    title(c, "Soft robotics, measured", 48, 120, 27)
    paragraph(
        c,
        "I build variable-stiffness soft robotic prototypes and revise tube configurations after physical tests. "
        "An LSM303AGR accelerometer and ESP32 stream measurements over Wi-Fi to MATLAB; much of the job is making "
        "power and communication reliable enough to trust the experiment.",
        375, 157, 525, 10.5, 15,
    )
    c.showPage()


def page_fabrication(c):
    base(c, 6, "04  /  FABRICATION & CONTACT")
    label(c, "UCSD JACOBS MACHINE SHOP  •  JAN-SEP 2026", 48, 465, BLUE)
    title(c, "The drawing has to survive the shop", 48, 425, 35)
    image_cover(c, ROOT / "public/images/plasma-cutting.jpg", 48, 171, 412, 233, (0.48, 0.62))
    label(c, "PLASMA CUTTING  /  MACHINE SHOP", 48, 154, MUTED, 8)
    paragraph(
        c,
        "As an engineering tutor and assistant, I helped students turn drawings into workable setups on the Haas Mini Mill, "
        "manual mill, drill press, and 3D printers. Fixturing, access, and inspection usually mattered before any cut.",
        498, 391, 414, 11.5, 17,
    )
    paragraph(
        c,
        "I advised teams on workholding and manufacturability, helped diagnose tolerance problems, and made a "
        "waterjet-cut Z-mount holder to organize shop tooling. That shop feedback carries into how I package parts "
        "for robots and aerospace hardware.",
        498, 294, 414, 11, 16,
    )
    line(c, 48, 121, 912, 121, INK, 1)
    label(c, "CONTACT", 48, 94, ORANGE)
    paragraph(c, "Marcus Greenan  ·  La Jolla, CA", 48, 81, 380, 11, 15, INK, True)
    paragraph(c, "mgreenan@ucsd.edu  ·  (510) 640-9217", 48, 62, 380, 10, 14, MUTED)
    label(c, "FULL PROJECT DETAILS + CURRENT RESUME", 545, 92, BLUE, 8)
    paragraph(c, "marcusgreenan.com", 545, 79, 310, 13, 17, INK, True)
    c.linkURL("https://www.marcusgreenan.com", (545, 62, 830, 102), relative=0)
    c.showPage()


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(OUT), pagesize=(W, H), pageCompression=1)
    c.setTitle("Marcus Greenan | SpaceX Engineering Portfolio")
    c.setAuthor("Marcus Greenan")
    c.setSubject("Selected aerospace structures, robotics, research, and fabrication work")
    for page in [page_cover, page_daedalus, page_eyelet, page_robot, page_research, page_fabrication]:
        page(c)
    c.save()
    print(OUT)


if __name__ == "__main__":
    build()
