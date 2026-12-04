"""프로필 README용 프로젝트 카드(SVG) 생성. 프로젝트를 추가하려면 CARDS에 한 줄 넣고 실행:
    python assets/make_cards.py
"""
from html import escape
from pathlib import Path

CARDS = [
    # (파일명, 이모지, 제목, 질문, 지표1, 지표2, 태그, 강조색, 심화 여부)
    ("apt", "🏢", "Seoul Apartment Price", "서울 아파트값은 무엇이 결정할까?",
     "R² 0.412 → 0.655", "위치 통제로 누락변수 편의 측정", ["Regression", "VIF", "Interaction"], "#45aaf2", True),
    ("subway", "🚇", "Subway × Weather", "비 오는 날 지하철 승객은 줄어들까?",
     "비 효과 −2.3%", "교란 5단계 통제 · 예측 MAPE 2.92%", ["Regression", "Time Series", "RF"], "#26de81", True),
    ("fraud", "💳", "Card Fraud Detection", "사기 0.12%, 어떤 숫자를 믿어야 할까?",
     "상위 100건 중 58건 적중", "PR-AUC 무작위의 97배 · 검증 함정 3종", ["Imbalanced", "Boosting", "Cost Analysis"], "#fc5c65", True),
    ("churn", "🛒", "E-commerce Churn", "이 고객, 6개월 안에 다시 살까?",
     "정의만 바꿔도 AUC 0.80 → 1.00", "누수·생존편향 검증 · 쿠폰 기대이익", ["Classification", "Leakage", "Profit"], "#f7b731", True),
]
FONT = "'Segoe UI','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif"


def card(emoji, title, question, m1, m2, tags, color, advanced):
    tag_svg, x = [], 24
    for t in tags:
        w = 14 + 7.2 * len(t)
        tag_svg.append(f'<rect x="{x}" y="160" width="{w:.0f}" height="22" rx="11" fill="{color}" fill-opacity="0.15"/>'
                       f'<text x="{x + w / 2:.0f}" y="175" class="tag" text-anchor="middle">{escape(t)}</text>')
        x += w + 8
    badge = (f'<rect x="318" y="18" width="78" height="20" rx="10" fill="{color}"/>'
             f'<text x="357" y="32" class="badge" text-anchor="middle">ADVANCED</text>') if advanced else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="200" viewBox="0 0 420 200">
<style>
  text {{ font-family: {FONT}; }}
  .title {{ font-size: 19px; font-weight: 700; fill: #e6edf3; }}
  .q {{ font-size: 13.5px; fill: #9da7b3; }}
  .m {{ font-size: 20px; font-weight: 800; fill: {color}; }}
  .m2 {{ font-size: 13px; fill: #c9d1d9; }}
  .tag {{ font-size: 11.5px; font-weight: 600; fill: {color}; }}
  .badge {{ font-size: 10.5px; font-weight: 800; fill: #0d1117; letter-spacing: .5px; }}
  .bar {{ animation: grow 1.2s ease-out forwards; transform-origin: left; transform: scaleX(0); }}
  @keyframes grow {{ to {{ transform: scaleX(1); }} }}
</style>
<defs><clipPath id="card"><rect x="1" y="1" width="418" height="198" rx="14"/></clipPath><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#161b22"/><stop offset="1" stop-color="#0d1117"/></linearGradient></defs>
<rect x="1" y="1" width="418" height="198" rx="14" fill="url(#bg)" stroke="{color}" stroke-opacity="0.45"/>
<rect class="bar" x="1" y="1" width="418" height="5" fill="{color}" clip-path="url(#card)"/>
{badge}
<text x="24" y="44" class="title">{emoji} {escape(title)}</text>
<text x="24" y="74" class="q">{escape(question)}</text>
<text x="24" y="122" class="m">{escape(m1)}</text>
<text x="24" y="143" class="m2">{escape(m2)}</text>
{"".join(tag_svg)}
</svg>'''


for name, *args in CARDS:
    Path(__file__).with_name(f"card_{name}.svg").write_text(card(*args), encoding="utf-8")
print(f"{len(CARDS)} cards written")
