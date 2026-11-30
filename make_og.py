#!/usr/bin/env python3
# 공유 미리보기 이미지(1200x630) 생성
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 630
SANS = "/workspace/work/youtube-jaehu/fonts/NotoSansKR-VF.ttf"
BLACK = "/workspace/work/youtube-jaehu/fonts/BlackHanSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# 세로 그라데이션 배경
base = Image.new("RGB", (W, H), "#0c2416")
d = ImageDraw.Draw(base)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(12 + 14 * t), int(36 + 40 * t), int(22 + 26 * t)))

# 오른쪽 위 라임 글로우
glow = Image.new("L", (W, H), 0)
gd = ImageDraw.Draw(glow)
gd.ellipse([760, -260, 1420, 400], fill=110)
glow = glow.filter(ImageFilter.GaussianBlur(150))
lime = Image.new("RGB", (W, H), (150, 200, 60))
base = Image.composite(lime, base, glow.point(lambda v: int(v * 0.55)))

img = base.convert("RGBA")
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(overlay)

# 배지
bx, by, bw, bh = 80, 76, 350, 62
d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=31, fill=(255, 255, 255, 26),
                    outline=(215, 243, 107, 170), width=2)
d.ellipse([bx + 24, by + 26, bx + 38, by + 40], fill=(215, 243, 107, 255))

# 통계 칩
chips = [("20", "종 모음"), ("12", "곤충 사육"), ("8", "낚시 입문")]
x = 82
nf, lf = font(BLACK, 40), font(SANS, 26)
for num, label in chips:
    tw = d.textlength(label, font=lf)
    nw = d.textlength(num, font=nf)
    w = int(36 + nw + 12 + tw + 36)
    d.rounded_rectangle([x, 486, x + w, 486 + 74], radius=20, fill=(255, 255, 255, 22),
                        outline=(255, 255, 255, 46), width=2)
    x += w + 14

# 장식 원
d.ellipse([980, 330, 1180, 530], outline=(215, 243, 107, 70), width=3)
d.ellipse([1010, 360, 1150, 500], outline=(215, 243, 107, 46), width=2)

img = Image.alpha_composite(img, overlay)
d = ImageDraw.Draw(img)

d.text((bx + 52, by + 15), "재후곤충TV SHOP", font=font(SANS, 28), fill=(234, 251, 208, 255))
d.text((80, 178), "곤충 키우기부터", font=font(BLACK, 86), fill=(255, 255, 255, 255))
d.text((80, 282), "첫 낚시까지", font=font(BLACK, 86), fill=(215, 243, 107, 255))
d.text((82, 412), "영상에서 직접 쓰는 물건 20종을 한곳에 모았습니다.", font=font(SANS, 31), fill=(201, 226, 198, 255))

x = 82
for num, label in chips:
    tw = d.textlength(label, font=lf)
    nw = d.textlength(num, font=nf)
    d.text((x + 36, 486 + 17), num, font=nf, fill=(215, 243, 107, 255))
    d.text((x + 36 + nw + 12, 486 + 30), label, font=lf, fill=(214, 235, 210, 255))
    x += int(36 + nw + 12 + tw + 36) + 14

img.convert("RGB").save("/workspace/work/jaehu-shop/og.png", optimize=True)
print("og.png saved")
