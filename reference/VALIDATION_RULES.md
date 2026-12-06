# VALIDATION RULES — 판본 재현 및 JSON 무결성 검증 규칙

## 1. JSON Schema 검증 (Structural Integrity)
- 모든 `page_NNN.json`은 `data/schemas/page.schema.json`을 통과해야 한다.
- `original_textbook_master.json`은 `data/schemas/original_textbook.schema.json`을 통과해야 한다.
- `reading_order`에 나열된 모든 `block_id`는 `text_blocks`에 정확히 1회 존재해야 하며 누락·중복이 없어야 한다.

## 2. 판본 구조 검증 (Layout & Slot Parity)
- **페이지 수 일치**: 원본 대상 페이지 수와 신규 교재 페이지 수 100% 일치
- **페이지 유형 일치**: 각 페이지의 `page_type` 및 `layout_id` 100% 일치
- **블록/문항 수량 일치**: 페이지별 `text_blocks` 개수, 유형 박스 개수, 문항 개수, 서술형 단계 수 일치
- **좌표 경계 검사**: 모든 블록의 `x + width <= 210 mm`, `y + height <= 297 mm`

## 3. 콘텐츠 및 텍스트 넘침 검증 (Overflow & Math Check)
- 신규 블록 글자 수가 원본 블록 글자 수 대비 **135% 초과** 시 `WARNING` (넘침 위험), **165% 초과** 시 `FAIL` (콘텐츠 재작성 필요)
- 모든 LaTeX 수식의 `$` 짝 일치 및 `\frac{...}{...}` 괄호 균형 검사
- 도형/삽화 에셋 참조(`assets/figures/FIG_PNNN_NN.png`) 실존 여부 검사
