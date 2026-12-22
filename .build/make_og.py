from PIL import Image, ImageDraw, ImageFont
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
W, H = 1200, 630
SOFT = "#F4F2EE"
INK = "#1E2226"
SUB = "#55595E"
MUTE = "#6E747A"
LINE = "#E4E0D8"
ACCENT = "#7A5230"
TINT = "#F3ECE3"

im = Image.new("RGB", (W, H), SOFT)
d = ImageDraw.Draw(im)
ttf = root / ".build" / "ttf"
f_label = ImageFont.truetype(str(ttf / "Pretendard-Bold.otf"), 23)
f_h = ImageFont.truetype(str(ttf / "GowunBatang-Bold.ttf"), 50)
f_lead = ImageFont.truetype(str(ttf / "Pretendard-Medium.otf"), 24)
f_small = ImageFont.truetype(str(ttf / "Pretendard-Regular.otf"), 19)
f_score = ImageFont.truetype(str(ttf / "Pretendard-Bold.otf"), 21)

label = "서울 송파·성동 · 아파트 리모델링"
lw = d.textlength(label, font=f_label)
d.rectangle([56, 58, 56 + lw + 28, 104], fill=TINT)
d.text((70, 67), label, font=f_label, fill=ACCENT)

d.text((54, 138), "구축 아파트 리모델링,", font=f_h, fill=INK)
d.text((54, 208), "현장 상주 소장이 맡습니다", font=f_h, fill=INK)

d.text((56, 300), "철거·목공·타일·가구·조명까지", font=f_lead, fill=SUB)
d.text((56, 338), "매일 단톡방으로 공정 사진을 공유합니다", font=f_lead, fill=SUB)

d.line([(56, 422), (640, 422)], fill=LINE, width=2)
d.text((56, 448), "1일 1현장 · 1년 하자보수 · 매일 공유", font=f_score, fill=ACCENT)
d.text((56, 490), "행당한진타운 32평 · 거여쌍용2차 38평 · 가락한신 30평", font=f_small, fill=MUTE)
d.text((56, 554), "인테리어더스 · 010-4823-4857 · 송파구 동남로11길 9", font=f_small, fill=MUTE)

photo = Image.open(root / "img" / "hero.jpg").convert("RGB")
tw, th = 460, 520
r = max(tw / photo.width, th / photo.height)
photo = photo.resize((round(photo.width * r), round(photo.height * r)), Image.LANCZOS)
left = (photo.width - tw) // 2
top = (photo.height - th) // 2
photo = photo.crop((left, top, left + tw, top + th))
px, py = 690, 52
im.paste(photo, (px, py))
d.rectangle([px, py, px + tw - 1, py + th - 1], outline=LINE, width=2)
d.text((px + 2, py + th + 10), "거여쌍용2차 38평 · 거실 (2025.12 마감)", font=f_small, fill=MUTE)

im.save(root / "img" / "og.jpg", quality=93)
print("og saved", im.size)
