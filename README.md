# 초등수학 6-2 · 1. 분수의 나눗셈 (정통 학습서 리믹스 판본)

> **GitHub Pages 레퍼런스 포털**: https://kingspledu.github.io/math62-unit1-remix/

`TEXTBOOK BLUEPRINT (초등수학 6-2)` 판본 아키텍처와 `reading-illustration-pipeline-meta` 실사 삽화 생성 파이프라인을 결합하여 제작한 **초등수학 6-2 1단원 정통 학습서 리믹스 본책(28쪽) + 정답 및 풀이 별책(14쪽)** 전체 소스 및 레퍼런스 저장소입니다.

## 주요 산출물
- **본책 A4 인쇄용 PDF (28쪽, `p.007~034`)**: `dist/math62_unit1_textbook.pdf`
- **정답 및 풀이 별책 A4 PDF (14쪽, 빠른 정답 + 자세한 풀이)**: `dist/math62_unit1_solutions.pdf`
- **웹 열람용 HTML**: `dist/math62_unit1_textbook.html`, `dist/math62_unit1_solutions.html`
- **통합 데이터셋 & 삽화 매니페스트**: `data/unit_001_remix.json`, `data/characters.json`, `data/illustration_prompts.json`, `data/illustrations_manifest.json`
- **실사 삽화 에셋**:
  - 캐릭터 턴어라운드 2장 (`assets/raw_sheets/char_minsu.png`, `char_jiyoon.png`)
  - 고해상도 단독 히어로 2장 (`HERO_01.png`, `HERO_02.png` → `1023×758`)
  - 2×3 와이드 시트 3장 (`SH_2x3_01~03.png` → 18컷, `1.83:1 ~ 2.27:1` 네이티브 와이드 비율)

## 폴더 구조
```text
math62-unit1-remix/
├── index.html                  # GitHub Pages 인터랙티브 레퍼런스 포털
├── README.md                   # 프로젝트 문서 및 재현 가이드
├── package.json                # KaTeX 의존성
├── data/
│   ├── unit_001_remix.json     # 28쪽·5개념·24유형·118문항+해설 통합 JSON
│   ├── characters.json         # 초등 6학년 주인공 2명(민수·지윤) 일관성 바이블
│   ├── illustration_prompts.json # 단독 히어로 2장 + 2×3 시트 3장 프롬프트
│   └── illustrations_manifest.json # 20컷 최종 삽화 매핑 매니페스트
├── assets/
│   ├── katex/                  # GitHub Pages 정적 수학 렌더링용 KaTeX CSS/폰트
│   ├── raw_sheets/             # Google Flow 원본 시트 (턴어라운드·히어로·2×3·2×2)
│   └── illustrations/          # Pillow 자동 여백 절단·분할 완료 PNG 컷
├── scripts/
│   ├── math_utils.py           # Fraction 기반 정확 연산·LaTeX 포맷터
│   ├── svg_assets.py           # 22종 정밀 수학 도형·수직선·분수막대 SVG 생성기
│   ├── part1_intro_cycle1.py   # PAGE_007~018 (도입·A[1]·B[1])
│   ├── part2_cycle2.py         # PAGE_019~029 (A[2]·B[2]·집중 공략)
│   ├── part3_stage_c_closing.py # PAGE_030~034 (C단계·경시수준·수학 놀이터+)
│   ├── build_dataset.py        # 전 문항 산술·LaTeX·구조 자동 검증 및 JSON 빌드
│   ├── build_illustration_prompts.py # 캐릭터 토큰 자동 주입 프롬프트 빌더
│   ├── split_sheets.py         # 우측 14% 워터마크 절단 & 히어로/2×3 6분할 Pillow 스크립트
│   ├── render_books.mjs        # KaTeX 정적 HTML/CSS 본책·해설지 렌더러
│   └── verify_layout.py        # Chrome Headless 전 42쪽 0px 오버플로우 자동 검증기
├── reference/                  # 원본 판본 블루프린트 메타 데이터 & 가이드
└── dist/                       # 최종 HTML 및 인쇄용 A4 PDF (본책 28쪽 + 해설지 14쪽)
```

## 전체 재현 방법 (Reproduction Guide)
필요 환경: **Python 3.10+** (`Pillow`), **Node.js 20+**, **Google Chrome**

```bash
# 1. 저장소 클론 및 의존성 설치
git clone https://github.com/kingspledu/math62-unit1-remix.git
cd math62-unit1-remix
npm install
pip install pillow

# 2. 1단원 데이터셋 빌드 & 수학 정오답/LaTeX 자동 검증
python scripts/build_dataset.py

# 3. (삽화 재생성 시) 프롬프트 JSON 생성 → Google Flow에서 5장 생성 후 assets/raw_sheets/ 저장
python scripts/build_illustration_prompts.py
python scripts/split_sheets.py

# 4. 본책(28쪽) + 해설지(14쪽) HTML 생성 및 전 페이지 0px 오버플로우 검증
node scripts/render_books.mjs
python scripts/verify_layout.py

# 5. Chrome Headless로 인쇄용 A4 PDF 출력
chrome --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=dist/math62_unit1_textbook.pdf dist/math62_unit1_textbook.html
chrome --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=dist/math62_unit1_solutions.pdf dist/math62_unit1_solutions.html
```
