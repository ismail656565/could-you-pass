"""Kontaktübersicht der 10 Style-Frames → design-previews/comparison-board.png"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).resolve().parent.parent / 'design-previews'
T = [('flagcade', 'A · FLAGCADE'), ('grand-quiz', 'B · THE GRAND QUIZ'), ('passport-quest', 'C · PASSPORT QUEST'), ('flag-league', 'D · FLAG LEAGUE'), ('flag-investigators', 'E · FLAG INVESTIGATORS')]
CW, SH, LH, PAD, HEAD = 540, 960, 304, 30, 70
board = Image.new('RGB', (PAD + len(T) * (CW + PAD), HEAD + SH + PAD + LH + PAD * 2), '#EDEBE6')
dr = ImageDraw.Draw(board)
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
except Exception:
    font = ImageFont.load_default()
for i, (k, name) in enumerate(T):
    x = PAD + i * (CW + PAD)
    dr.text((x, 18), name, fill='#111', font=font)
    board.paste(Image.open(D / f'{k}-short.png').convert('RGB').resize((CW, SH)), (x, HEAD))
    board.paste(Image.open(D / f'{k}-long.png').convert('RGB').resize((CW, LH)), (x, HEAD + SH + PAD))
board.save(D / 'comparison-board.png')
print(board.size)
