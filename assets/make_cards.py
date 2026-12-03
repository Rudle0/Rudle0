"""프로필 README용 프로젝트 카드(SVG) 생성. 프로젝트를 추가하려면 CARDS에 한 줄 넣고 실행:
    python assets/make_cards.py
"""
from html import escape
from pathlib import Path

CARDS = [
    # (파일명, 이모지, 제목, 질문, 지표1, 지표2, 태그, 강조색, 심화 여부)
    ("power", "⚡", "Power Demand Forecast", "내일 전국 전력수요를 얼마나 정확히 예측할 수 있을까?",
     "MAPE 3.32%", "naive 대비 오차 −45%", ["Time Series", "Public Data", "GBM"], "#f7b731", True),
    ("segment", "🛒", "Customer Segmentation", "고객 세분화는 정말 쓸모 있을까?",
     "1.06M 거래", "군집 검증 4단계", ["Clustering", "RFM", "Validation"], "#26de81", True),
    ("abtest", "📧", "Email A/B Test", "6.4만 명 실험, 어떤 이메일을 보내야 할까?",
     "전환율 +119%", "검정력 96%", ["Hypothesis Test", "Bootstrap"], "#45aaf2", False),
    ("diamond", "💎", "Diamond Price Paradox", "왜 좋은 컷의 다이아몬드가 더 싸 보일까?",
     "R² 0.982", "교란 변수 통제", ["EDA", "Regression"], "#a55eea", False),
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
