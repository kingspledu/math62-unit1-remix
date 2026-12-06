# AI MASTER REFERENCE — 초등수학 6-2 (TEXTBOOK BLUEPRINT)

> **목적**: 이 문서와 연결된 JSON 데이터베이스만으로 AI가 원본 PDF(`초등수학 6-2.pdf`)를 직접 열지 않고도 **동일한 판본 규격·레이아웃·디자인·교육 전개 구조**를 유지한 신규 교재를 독립 제작할 수 있도록 하는 마스터 지침서입니다.

## 1. 원본 교재 개요
- **교재명**: 초등수학 6-2
- **원본 규격**: A4 (`210 × 297 mm`, `595 × 842 pt`), 전체 182쪽 (300 DPI 스캔본)
- **현재 디지털화 범위**: `p.001~034` (표지·구성·학습법·차례 + **1단원 분수의 나눗셈 전 페이지 28쪽**, 문항 001~118 전수 수록)
- **전체 6단원 목차**:
  1. 분수의 나눗셈 (`p.007~034`, 28쪽) — **100% 디지털화 완료**
  2. 소수의 나눗셈 (`p.035~064`, 30쪽)
  3. 공간과 입체 (`p.065~096`, 32쪽)
  4. 비례식과 비례배분 (`p.097~126`, 30쪽)
  5. 원의 둘레와 넓이 (`p.127~154`, 28쪽)
  6. 원기둥, 원뿔, 구 (`p.155~182`, 28쪽)

## 2. 데이터 참조 계층 (AI 필수 로딩 순서)
AI가 신규 교재를 생성할 때는 아래 순서로 JSON을 참조한다.
1. `data/architecture/book_architecture.json` — 전체 단원 구성, 페이지 유형, 반복 패턴
2. `data/architecture/page_templates.json` — 페이지 유형별 고정 좌표 슬롯
3. `data/design/design_tokens.json`, `colors.json`, `typography.json`, `grid_system.json`, `styles.json` — 디자인 토큰 및 타이포그래피
4. `data/components/components.json`, `component_schemas.json` — 컴포넌트 규격 및 글자 수 제한
5. `data/learning/learning_structure.json`, `problem_rules.json`, `exercise_patterns.json` — 3단계 나선형 학습 구조(A→B→C) 및 수학 문항 생성 규칙
6. `data/original/pages/page_NNN.json` — 페이지별 원문 블록, LaTeX 수식, 좌표, 크롭 도형 에셋

## 3. 절대 불변 원칙 (고정 요소 vs 가변 요소)
- **AI는 디자인과 레이아웃을 변경할 수 없다.** (페이지 수, 2단 중앙 구분선 `x=108mm`, 단계별 색상, 문항 수, 난이도 상승 순서 고정)
- **AI는 가변 콘텐츠 슬롯만 생성한다.** (단원 주제/소재, 등장인물, 수치·분수, 문장제 상황, 삽화 주제)
- **텍스트 넘침 금지**: 신규 생성 텍스트가 원본 슬롯의 허용 길이를 초과하면 레이아웃을 늘리지 말고 콘텐츠를 축약·재생성한다.
- **수식 정합성**: 모든 수학 수식은 표준 LaTeX(`$\frac{a}{b}$`, `$1\frac{2}{3}$`, `$\div$`, `$\times$`, `$\square$`)로 표기하며, 정답과 풀이의 수학적 정확성을 반드시 검증한다.

## 4. 신규 교재 제작 절차
1. 대상 페이지 ID(`PAGE_008`, `PAGE_014`, `PAGE_029`, `PAGE_033` 등)의 `page_NNN.json`을 로드한다.
2. 각 `text_blocks`의 `block_id`, `component_type`, `style_id`, `position`은 그대로 복사한다.
3. 고정 라벨(`A단계`, `유형 005`, `대표 문제`, `서술형`, `1단계`, `2단계`, `[ ]`)은 유지하고 가변 텍스트/수식만 신규 주제로 교체한다.
4. `data/schemas/content.schema.json` 및 `engine/validator.js`로 구조·수량·길이 검증을 통과시킨다.
5. `engine/renderer.js`로 A4 판본 HTML/CSS 및 PDF로 렌더링한다.
