import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import katex from 'katex';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const DATA_PATH = path.join(ROOT, 'data', 'unit_001_remix.json');
const MANIFEST_PATH = path.join(ROOT, 'data', 'illustrations_manifest.json');
const DIST_DIR = path.join(ROOT, 'dist');
const KATEX_CSS_REL = '../assets/katex/katex.min.css';

fs.mkdirSync(DIST_DIR, { recursive: true });
const dataset = JSON.parse(fs.readFileSync(DATA_PATH, 'utf-8'));
const SVGS = dataset.svg_registry || {};
const ILL_MANIFEST = fs.existsSync(MANIFEST_PATH)
  ? JSON.parse(fs.readFileSync(MANIFEST_PATH, 'utf-8'))
  : { generated: {}, by_page: {}, by_problem: {} };

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

/** Render inline $...$ LaTeX expressions with local KaTeX into static HTML. */
function renderMathText(raw) {
  if (!raw) return '';
  const parts = String(raw).split(/(\$[^$]+\$)/g);
  return parts
    .map((part) => {
      if (part.startsWith('$') && part.endsWith('$') && part.length >= 2) {
        const expr = part.slice(1, -1);
        try {
          return katex.renderToString(expr, {
            throwOnError: false,
            displayMode: false,
            strict: false,
          });
        } catch {
          return escapeHtml(part);
        }
      }
      return escapeHtml(part).replace(/\n/g, '<br>');
    })
    .join('');
}

function pad3(n) {
  return String(n).padStart(3, '0');
}

function pad2(n) {
  return String(n).padStart(2, '0');
}

function badgeClass(label) {
  if (label === '대표 문제') return 'badge-rep';
  if (label === '서술형') return 'badge-narrative';
  if (label === '경시수준') return 'badge-olympiad';
  if (label === '통합교과') return 'badge-inter';
  if (label === '집중 공략') return 'badge-focus';
  if (label === '문해력') return 'badge-literacy';
  return 'badge-default';
}

function diffClass(diff) {
  if (diff === 'B-') return 'diff-bminus';
  if (diff === 'B0') return 'diff-b0';
  if (diff === 'B+') return 'diff-bplus';
  if (diff === 'C') return 'diff-c';
  return 'diff-a';
}

function renderBadges(badges = []) {
  return badges
    .map((b) => `<span class="tag-badge ${badgeClass(b)}">${escapeHtml(b)}</span>`)
    .join('');
}

function renderTypeBox(tb) {
  const focusCls = tb.is_focus ? 'type-box focus-box' : 'type-box';
  const focusTag = tb.is_focus
    ? '<span class="tag-badge badge-focus">집중 공략</span>'
    : tb.tag
    ? `<span class="tag-badge ${badgeClass(tb.tag)}">${escapeHtml(tb.tag)}</span>`
    : '';
  const bulletsHtml = tb.bullets
    .map((b) => `<li>${renderMathText(b)}</li>`)
    .join('');
  return `
    <div class="${focusCls}">
      <div class="type-box-head">
        <span class="type-pill">${tb.is_focus ? '집중' : '유형'} ${escapeHtml(tb.type_num)}</span>
        <span class="type-title">${escapeHtml(tb.title)}</span>
        ${focusTag}
      </div>
      <div class="type-ref">${escapeHtml(tb.concept_ref)}</div>
      <ul class="type-bullets">${bulletsHtml}</ul>
      <div class="type-example">${renderMathText(tb.example)}</div>
    </div>
  `;
}

function renderProblem(prob, stage) {
  const isStageA = stage === 'A';
  const isStageC = stage === 'C';
  const numColor =
    stage === 'A'
      ? 'num-a'
      : stage === 'B_FOCUS'
      ? 'num-focus'
      : stage === 'C'
      ? 'num-c'
      : 'num-b';

  const diffBadge =
    !isStageA && !isStageC && prob.difficulty
      ? `<span class="diff-badge ${diffClass(prob.difficulty)}">${escapeHtml(prob.difficulty)}</span>`
      : '';

  const svgHtml =
    prob.svg_id && SVGS[prob.svg_id]
      ? `<div class="prob-svg">${SVGS[prob.svg_id]}</div>`
      : '';

  const illEntry = ILL_MANIFEST.by_problem && ILL_MANIFEST.by_problem[prob.number];
  const illHtml = illEntry
    ? `<div class="prob-photo ${isStageC ? 'prob-photo-c' : 'prob-photo-b'}"><img src="${escapeHtml(
        illEntry.path
      )}" alt="${escapeHtml(illEntry.id)}" /></div>`
    : '';

  const condHtml =
    prob.condition_lines && prob.condition_lines.length
      ? `<div class="cond-box"><div class="cond-title">조건</div><ul>${prob.condition_lines
          .map((c) => `<li>${renderMathText(c)}</li>`)
          .join('')}</ul></div>`
      : '';

  let subHtml = '';
  if (prob.sub_items && prob.sub_items.length) {
    subHtml = `<div class="sub-grid">${prob.sub_items
      .map(
        (s) =>
          `<div class="sub-item"><span class="sub-lbl">${escapeHtml(s.label)}</span> <span class="sub-expr">${renderMathText(
            s.expr
          )}</span></div>`
      )
      .join('')}</div>`;
  }

  let narrativeHtml = '';
  if (prob.narrative_steps && prob.narrative_steps.length) {
    narrativeHtml = `<div class="narrative-box">${prob.narrative_steps
      .map(
        (st) =>
          `<div class="narrative-row"><span class="narrative-step">${escapeHtml(st)}</span><div class="narrative-line"></div></div>`
      )
      .join('')}</div>`;
  }

  const ansBoxHtml = prob.answer_box
    ? `<div class="ans-line"><span class="ans-bracket">[ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ]</span>${
        prob.answer_unit ? `<span class="ans-unit">${escapeHtml(prob.answer_unit)}</span>` : ''
      }</div>`
    : '';

  const cls = isStageC ? 'problem-card problem-c' : isStageA ? 'problem-card problem-a' : 'problem-card problem-b';

  return `
    <div class="${cls}">
      <div class="prob-head">
        ${diffBadge}
        <span class="prob-num ${numColor}">${escapeHtml(prob.number)}</span>
        ${renderBadges(prob.badges)}
      </div>
      <div class="prob-stem">${renderMathText(prob.stem)}</div>
      ${condHtml}
      ${illHtml}
      ${svgHtml}
      ${subHtml}
      ${narrativeHtml}
      ${ansBoxHtml}
    </div>
  `;
}

function renderRunningHeaderFooter(page, solRefText) {
  const isOdd = page.page_number % 2 === 1;
  const stageClass =
    page.stage === 'A'
      ? 'hdr-a'
      : page.stage === 'B_FOCUS'
      ? 'hdr-focus'
      : page.stage === 'C'
      ? 'hdr-c'
      : page.stage === 'CLOSING'
      ? 'hdr-intro'
      : 'hdr-b';

  const topHtml =
    page.page_type === 'unit_intro'
      ? ''
      : `<div class="page-header ${isOdd ? 'odd' : 'even'}">
          <div class="stage-chip ${stageClass}">${escapeHtml(page.stage_label || '')}</div>
          ${isOdd && solRefText ? `<div class="sol-ref">↪ ${escapeHtml(solRefText)}</div>` : ''}
        </div>`;

  const footerHtml = isOdd
    ? `<div class="page-footer odd"><span class="foot-unit">1. 분수의 나눗셈</span><span class="foot-num">${pad3(
        page.page_number
      )}</span></div>`
    : `<div class="page-footer even"><span class="foot-num">${pad3(
        page.page_number
      )}</span><span class="foot-unit">초등수학 6-2</span></div>`;

  return { topHtml, footerHtml };
}

function renderTextbookPage(page, solRefMap) {
  const solRefText = solRefMap[page.page_number] || '';
  const { topHtml, footerHtml } = renderRunningHeaderFooter(page, solRefText);

  if (page.page_type === 'unit_intro') {
    const goalsHtml = page.learning_goals
      .map((g, i) => `<li><span class="goal-idx">${i + 1}</span><span>${escapeHtml(g)}</span></li>`)
      .join('');
    const rowsHtml = page.study_plan
      .map(
        (r) => `<tr>
          <td class="col-day">${escapeHtml(r.day)}</td>
          <td class="col-stage">${escapeHtml(r.stage)}</td>
          <td class="col-content">${escapeHtml(r.content)}</td>
          <td class="col-pages">${escapeHtml(r.pages)}</td>
          <td class="col-items">${escapeHtml(r.items)}</td>
          <td class="col-check">○ / △</td>
        </tr>`
      )
      .join('');

    const introPhoto = ILL_MANIFEST.by_page && ILL_MANIFEST.by_page.intro_hero_photo;
    const introPhotoHtml = introPhoto
      ? `<div class="intro-hero-photo"><img src="${escapeHtml(introPhoto.path)}" alt="단원 도입" /></div>`
      : '';

    return `
      <section class="page page-intro" data-page="${page.page_id}">
        <div class="intro-hero">
          <div class="intro-hero-left">
            <div class="intro-series">초등수학 6-2 · 정통 학습서 리믹스 판본</div>
            <div class="intro-title-row">
              <span class="intro-unit-num">${escapeHtml(page.unit_number)}</span>
              <div>
                <h1 class="intro-unit-title">${escapeHtml(page.unit_title)}</h1>
                <p class="intro-subtitle">${escapeHtml(page.unit_subtitle)}</p>
              </div>
            </div>
          </div>
          ${introPhotoHtml}
        </div>
        <div class="intro-banner-svg">${SVGS[page.svg_id] || ''}</div>
        <div class="intro-goals-box">
          <div class="intro-section-title">단원 학습 목표</div>
          <ul class="intro-goals">${goalsHtml}</ul>
        </div>
        <div class="intro-plan-box">
          <div class="intro-section-title">8일 표준 학습실천 계획표</div>
          <table class="plan-table">
            <thead>
              <tr>
                <th>일차</th><th>단계</th><th>학습 내용</th><th>쪽수</th><th>문항</th><th>자가 점검</th>
              </tr>
            </thead>
            <tbody>${rowsHtml}</tbody>
          </table>
        </div>
        ${footerHtml}
      </section>
    `;
  }

  if (page.page_type === 'stage_a_concept') {
    const c = page.concept;
    const notesHtml = c.notes
      .map(
        (n) => `<div class="concept-note">
          <div class="note-label">${escapeHtml(n.label)}</div>
          <div class="note-text">${renderMathText(n.text)}</div>
        </div>`
      )
      .join('');
    const rulesHtml = c.rules
      .map(
        (r) => `<div class="rule-item">
          <div class="rule-heading">${escapeHtml(r.heading)}</div>
          <div class="rule-body">${renderMathText(r.body)}</div>
          <div class="rule-example">${renderMathText(r.example)}</div>
        </div>`
      )
      .join('');
    const cSvg = c.svg_id && SVGS[c.svg_id] ? `<div class="concept-svg">${SVGS[c.svg_id]}</div>` : '';
    const conceptPhotoKey = c.code === '1-1' ? 'concept_1_1_photo' : c.code === '1-4' ? 'concept_1_4_photo' : null;
    const conceptPhoto = conceptPhotoKey && ILL_MANIFEST.by_page && ILL_MANIFEST.by_page[conceptPhotoKey];
    const conceptPhotoHtml = conceptPhoto
      ? `<div class="concept-side-photo"><img src="${escapeHtml(conceptPhoto.path)}" alt="실생활 속 분수의 나눗셈" /><div class="side-photo-cap">생활 속 분수의 나눗셈</div></div>`
      : '';
    const probsHtml = page.problems.map((pr) => renderProblem(pr, 'A')).join('');

    return `
      <section class="page page-stage-a" data-page="${page.page_id}">
        ${topHtml}
        <div class="stage-a-top">
          <div class="stage-a-left">
            <div class="stage-a-emblem">개념 Note</div>
            ${notesHtml}
            ${conceptPhotoHtml}
          </div>
          <div class="stage-a-right">
            <div class="concept-header">
              <span class="concept-code">${escapeHtml(c.code)}</span>
              <span class="concept-title">${escapeHtml(c.title)}</span>
            </div>
            <div class="concept-links">연계 유형: ${escapeHtml(c.type_links)}</div>
            <div class="concept-box">
              ${rulesHtml}
              ${cSvg}
            </div>
          </div>
        </div>
        <div class="stage-a-divider"><span>기본 문제 다잡기</span></div>
        <div class="stage-a-drills">
          ${probsHtml}
        </div>
        ${footerHtml}
      </section>
    `;
  }

  if (page.page_type === 'unit_closing') {
    const pondBg = ILL_MANIFEST.by_page && ILL_MANIFEST.by_page.closing_pond_bg;
    const playExprs = [
      { idx: '①', tex: '$\\frac{8}{9} \\div \\frac{2}{9}$' },
      { idx: '②', tex: '$\\frac{3}{4} \\div \\frac{1}{8}$' },
      { idx: '③', tex: '$5 \\div \\frac{5}{7}$' },
      { idx: '④', tex: '$2\\frac{1}{4} \\div \\frac{3}{4}$' },
      { idx: '⑤', tex: '$\\frac{5}{6} \\div \\frac{1}{6}$' },
      { idx: '⑥', tex: '$2\\frac{1}{2} \\div 1\\frac{1}{4}$' },
    ];
    const playFish = [
      { idx: 'ㄱ', val: '6' },
      { idx: 'ㄴ', val: '3' },
      { idx: 'ㄷ', val: '4' },
      { idx: 'ㄹ', val: '7' },
      { idx: 'ㅁ', val: '2' },
      { idx: 'ㅂ', val: '5' },
    ];
    const closingBoardHtml = pondBg
      ? `<div class="closing-photo-board">
          <img class="closing-bg-img" src="${escapeHtml(pondBg.path)}" alt="연못 배경" />
          <div class="closing-overlay">
            <div class="closing-row-top">
              ${playExprs
                .map(
                  (e) => `<div class="buoy-card"><span class="buoy-idx">${e.idx}</span><div class="buoy-math">${renderMathText(
                    e.tex
                  )}</div><span class="buoy-dot"></span></div>`
                )
                .join('')}
            </div>
            <div class="closing-mid-hint">▲ 위 나눗셈 식의 몫과 알맞은 아래 물고기를 선으로 이어 보세요. ▲</div>
            <div class="closing-row-bot">
              ${playFish
                .map(
                  (f) => `<div class="fish-card"><span class="fish-dot"></span><div class="fish-pill"><span class="fish-idx">${f.idx}</span><strong class="fish-val">${f.val}</strong></div></div>`
                )
                .join('')}
            </div>
          </div>
        </div>`
      : `<div class="closing-svg">${SVGS[page.svg_id] || ''}</div>`;

    return `
      <section class="page page-closing" data-page="${page.page_id}">
        ${topHtml}
        <div class="closing-card">
          <div class="closing-badge">단원 마무리 쉬어가기 활동</div>
          <h2 class="closing-title">${escapeHtml(page.title)}</h2>
          <p class="closing-inst">${escapeHtml(page.instruction)}</p>
          ${closingBoardHtml}
          <div class="closing-stamp-box">
            <div class="stamp-title">1단원 학습 완료 확인</div>
            <div class="stamp-row">
              <span>완료 날짜: 2026년 &nbsp;&nbsp;&nbsp;&nbsp;월 &nbsp;&nbsp;&nbsp;&nbsp;일</span>
              <span>맞힌 문항 수: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; / 118</span>
              <span class="stamp-circle">참 잘했어요!</span>
            </div>
          </div>
        </div>
        ${footerHtml}
      </section>
    `;
  }

  // Stage B / B_FOCUS / Stage C (2-column grid)
  const colHtml = page.columns
    .map((col) => {
      const inner = col.items
        .map((it) =>
          it.kind === 'type_box' ? renderTypeBox(it.data) : renderProblem(it.data, page.stage)
        )
        .join('');
      return `<div class="col-half">${inner}</div>`;
    })
    .join('');

  return `
    <section class="page page-two-col stage-${page.stage.toLowerCase()}" data-page="${page.page_id}">
      ${topHtml}
      <div class="two-col-body">
        ${colHtml}
      </div>
      ${footerHtml}
    </section>
  `;
}

// ------------------------------------------------------------------
// SOLUTIONS BOOKLET BUILDER (빠른 정답 + 자세한 풀이)
// ------------------------------------------------------------------
function collectAllProblems() {
  const list = [];
  for (const page of dataset.pages) {
    if (page.problems && page.problems.length) {
      for (const pr of page.problems) {
        list.push({ pageNumber: page.page_number, stage: page.stage, prob: pr });
      }
    }
    if (page.columns) {
      for (const col of page.columns) {
        for (const it of col.items) {
          if (it.kind === 'problem') {
            list.push({ pageNumber: page.page_number, stage: page.stage, prob: it.data });
          }
        }
      }
    }
  }
  return list;
}

function buildSolutionsHtml(allProblems) {
  const closingPage = dataset.pages.find((p) => p.page_type === 'unit_closing');

  // Quick Answer Key: 2 pages (Page 1: 001~060, Page 2: 061~118 + Closing)
  const quickPage1 = allProblems.slice(0, 56);
  const quickPage2 = allProblems.slice(56);

  function renderQuickRows(items) {
    return items
      .map(
        (it) => `<div class="qa-row">
          <span class="qa-num">${escapeHtml(it.prob.number)}</span>
          <span class="qa-pg">p.${pad3(it.pageNumber)}</span>
          <span class="qa-ans">${renderMathText(it.prob.answer)}</span>
        </div>`
      )
      .join('');
  }

  const solPages = [];

  // Solution Page 1: 빠른 정답 (1)
  solPages.push(`
    <section class="page sol-page" data-page="SOL_001">
      <div class="sol-banner">
        <div>
          <div class="sol-banner-sub">초등수학 6-2 · 1. 분수의 나눗셈 (정통 학습서 리믹스 판본)</div>
          <h1 class="sol-banner-title">정답 및 풀이 — 빠른 정답</h1>
        </div>
        <span class="sol-banner-pill">001 ~ 056</span>
      </div>
      <div class="qa-grid">
        ${renderQuickRows(quickPage1)}
      </div>
      <div class="page-footer odd"><span class="foot-unit">빠른 정답</span><span class="foot-num">01</span></div>
    </section>
  `);

  // Solution Page 2: 빠른 정답 (2)
  solPages.push(`
    <section class="page sol-page" data-page="SOL_002">
      <div class="page-header even">
        <div class="stage-chip hdr-intro">빠른 정답 (057 ~ 118 · 수학 놀이터 +)</div>
      </div>
      <div class="qa-grid">
        ${renderQuickRows(quickPage2)}
      </div>
      <div class="qa-closing-box">
        <strong>수학 놀이터 + (p.034)</strong> &nbsp; ${renderMathText(closingPage.answer)}
      </div>
      <div class="page-footer even"><span class="foot-num">02</span><span class="foot-unit">빠른 정답</span></div>
    </section>
  `);

  // Detailed Solutions: group into balanced pages (A-stage drill items are taller so 3 per col, B/C items 6-7 per col)
  const detailGroups = [];
  let current = [];
  let weight = 0;
  const MAX_WEIGHT = 15.5; // tuned for A4 2-column detailed solution page

  for (const item of allProblems) {
    const isDrill = item.prob.sub_items && item.prob.sub_items.length > 0;
    const isLong = item.prob.solution.split('\n').length >= 3 || (item.prob.badges || []).includes('서술형');
    const w = isDrill ? 3.8 : isLong ? 1.55 : 1.15;
    if (current.length > 0 && weight + w > MAX_WEIGHT) {
      detailGroups.push(current);
      current = [];
      weight = 0;
    }
    current.push(item);
    weight += w;
  }
  if (current.length > 0) detailGroups.push(current);

  // Build map: textbook page -> solution page number
  const tbPageToSolPage = {};
  detailGroups.forEach((grp, idx) => {
    const solPgNum = 3 + idx;
    for (const it of grp) {
      if (!tbPageToSolPage[it.pageNumber]) {
        tbPageToSolPage[it.pageNumber] = solPgNum;
      }
    }
    const isLast = idx === detailGroups.length - 1;
    const firstNum = grp[0].prob.number;
    const lastNum = grp[grp.length - 1].prob.number;

    const mid = Math.ceil(grp.length / 2);
    const leftItems = grp.slice(0, mid);
    const rightItems = grp.slice(mid);

    function renderSolCard(it) {
      const pr = it.prob;
      return `<div class="sol-card">
        <div class="sol-card-head">
          <span class="sol-num">${escapeHtml(pr.number)}</span>
          <span class="sol-src">본책 ${pad3(it.pageNumber)}쪽</span>
          ${renderBadges(pr.badges)}
          <span class="sol-ans-pill">답 ${renderMathText(pr.answer)}</span>
        </div>
        <div class="sol-body">${renderMathText(pr.solution)}</div>
      </div>`;
    }

    const closingSolHtml = isLast
      ? `<div class="sol-card sol-closing-card">
          <div class="sol-card-head">
            <span class="sol-num">활동</span>
            <span class="sol-src">본책 034쪽 · 수학 놀이터 +</span>
          </div>
          <div class="sol-body">${renderMathText(closingPage.solution)}</div>
        </div>`
      : '';

    const isOdd = solPgNum % 2 === 1;
    const footer = isOdd
      ? `<div class="page-footer odd"><span class="foot-unit">1. 분수의 나눗셈 · 자세한 풀이</span><span class="foot-num">${pad2(
          solPgNum
        )}</span></div>`
      : `<div class="page-footer even"><span class="foot-num">${pad2(
          solPgNum
        )}</span><span class="foot-unit">1. 분수의 나눗셈 · 자세한 풀이</span></div>`;

    solPages.push(`
      <section class="page sol-page" data-page="SOL_${pad3(solPgNum)}">
        <div class="page-header ${isOdd ? 'odd' : 'even'}">
          <div class="stage-chip hdr-c">자세한 풀이 (${firstNum} ~ ${lastNum})</div>
        </div>
        <div class="sol-two-col">
          <div class="col-half">${leftItems.map(renderSolCard).join('')}</div>
          <div class="col-half">${rightItems.map(renderSolCard).join('')}${closingSolHtml}</div>
        </div>
        ${footer}
      </section>
    `);
  });

  // Build textbook running header cross-reference strings
  const solRefMap = {};
  for (const p of dataset.pages) {
    if (p.page_number >= 8 && p.page_number <= 33) {
      const quickPg = p.page_number <= 21 ? '01' : '02';
      const detailPg = pad2(tbPageToSolPage[p.page_number] || 3);
      solRefMap[p.page_number] = `빠른 정답 ${quickPg}쪽, 자세한 풀이 ${detailPg}쪽`;
    } else if (p.page_number === 34) {
      solRefMap[34] = `빠른 정답 02쪽, 자세한 풀이 ${pad2(2 + detailGroups.length)}쪽`;
    }
  }

  return { solPagesHtml: solPages.join('\n'), solPageCount: solPages.length, solRefMap };
}

const SHARED_CSS = `
@page {
  size: 210mm 297mm;
  margin: 0;
}
* {
  box-sizing: border-box;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}
html, body {
  margin: 0;
  padding: 0;
  background: #E9ECEF;
  font-family: "Noto Sans KR", "Malgun Gothic", sans-serif;
  color: #1F242B;
}
@media print {
  html, body { background: #FFFFFF; }
  .page { margin: 0 !important; box-shadow: none !important; }
}
.page {
  width: 210mm;
  height: 297mm;
  background: #FFFFFF;
  position: relative;
  overflow: hidden;
  padding: 13mm 14mm 15mm 16mm;
  page-break-after: always;
  break-after: page;
  margin: 8mm auto;
  box-shadow: 0 2px 12px rgba(0,0,0,0.12);
}
.page:last-child {
  page-break-after: auto;
  break-after: auto;
}

/* Running Header & Footer */
.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 4.5mm;
  padding-bottom: 2mm;
  border-bottom: 0.45mm solid #DDE2E8;
}
.stage-chip {
  font-size: 9.2pt;
  font-weight: 800;
  padding: 1.2mm 3.5mm;
  border-radius: 2.5mm;
  color: #FFFFFF;
  letter-spacing: -0.2px;
}
.hdr-intro { background: #4D5F96; }
.hdr-a { background: #8C5A3C; }
.hdr-b { background: #5B9E38; }
.hdr-focus { background: #DF6B77; }
.hdr-c { background: #4A6FA5; }
.sol-ref {
  font-size: 8pt;
  color: #6B7280;
  font-weight: 500;
}
.page-footer {
  position: absolute;
  bottom: 7.5mm;
  left: 16mm;
  right: 14mm;
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  font-size: 8.5pt;
  color: #5C6470;
  border-top: 0.25mm solid #E5E7EB;
  padding-top: 1.5mm;
}
.page-footer.odd { justify-content: flex-end; gap: 4mm; }
.page-footer.even { justify-content: flex-start; gap: 4mm; }
.foot-num { font-weight: 800; font-size: 9.5pt; color: #2B3238; }

/* Intro Page (PAGE_007) */
.intro-hero {
  background: linear-gradient(135deg, #EEF1F9 0%, #FFFFFF 100%);
  border: 0.6mm solid #7C8EC4;
  border-radius: 4mm;
  padding: 5mm 6mm;
  margin-bottom: 5mm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 5mm;
}
.intro-hero-left { flex: 1; }
.intro-hero-photo {
  width: 64mm;
  height: 39mm;
  border-radius: 3mm;
  overflow: hidden;
  border: 0.5mm solid #7C8EC4;
  flex-shrink: 0;
  box-shadow: 0 2px 6px rgba(77, 95, 150, 0.16);
}
.intro-hero-photo img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.intro-series {
  font-size: 9pt;
  font-weight: 700;
  color: #4D5F96;
  margin-bottom: 2mm;
}
.intro-title-row {
  display: flex;
  align-items: center;
  gap: 5mm;
}
.intro-unit-num {
  font-size: 54pt;
  font-weight: 900;
  line-height: 1;
  color: #4D5F96;
  padding-right: 4mm;
  border-right: 0.7mm solid #7C8EC4;
}
.intro-unit-title {
  margin: 0 0 2mm 0;
  font-size: 26pt;
  font-weight: 900;
  color: #1F2937;
  letter-spacing: -0.5px;
}
.intro-subtitle {
  margin: 0;
  font-size: 9.8pt;
  color: #4B5563;
}
.intro-banner-svg { margin-bottom: 5mm; }
.intro-goals-box {
  background: #F8FAFC;
  border: 0.4mm solid #CBD5E1;
  border-radius: 3mm;
  padding: 4.5mm 5.5mm;
  margin-bottom: 6mm;
}
.intro-section-title {
  font-size: 10.8pt;
  font-weight: 800;
  color: #4D5F96;
  margin-bottom: 3mm;
  padding-left: 2.5mm;
  border-left: 1.2mm solid #7C8EC4;
}
.intro-goals {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 2.2mm;
  font-size: 9.5pt;
  line-height: 1.5;
}
.intro-goals li { display: flex; align-items: flex-start; gap: 2.5mm; }
.goal-idx {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 4.8mm;
  height: 4.8mm;
  border-radius: 50%;
  background: #7C8EC4;
  color: #FFF;
  font-size: 8pt;
  font-weight: 800;
  flex-shrink: 0;
  margin-top: 0.5mm;
}
.intro-plan-box { margin-top: 2mm; }
.plan-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 9pt;
}
.plan-table th {
  background: #4D5F96;
  color: #FFFFFF;
  padding: 2.6mm 2mm;
  font-weight: 700;
  border: 0.3mm solid #4D5F96;
}
.plan-table td {
  padding: 2.8mm 2.2mm;
  border: 0.3mm solid #CBD5E1;
  text-align: center;
}
.plan-table tbody tr:nth-child(even) { background: #F8FAFD; }
.plan-table td.col-day { font-weight: 800; color: #4D5F96; width: 12%; }
.plan-table td.col-stage { font-weight: 700; width: 16%; }
.plan-table td.col-content { text-align: left; padding-left: 3mm; }
.plan-table td.col-pages { width: 14%; font-weight: 600; }
.plan-table td.col-items { width: 13%; color: #4B5563; }
.plan-table td.col-check { width: 11%; color: #94A3B8; }

/* Stage A Split Layout */
.stage-a-top {
  display: flex;
  gap: 5mm;
  margin-bottom: 5mm;
}
.stage-a-left {
  width: 48mm;
  flex-shrink: 0;
}
.stage-a-emblem {
  background: #B74B6E;
  color: #FFF;
  font-size: 9pt;
  font-weight: 800;
  padding: 1.5mm 3mm;
  border-radius: 2mm;
  text-align: center;
  margin-bottom: 3mm;
}
.concept-note {
  background: #FDF5F7;
  border: 0.35mm solid #E3B3C3;
  border-radius: 2.5mm;
  padding: 2.8mm 3mm;
  margin-bottom: 3mm;
}
.note-label {
  font-size: 8.2pt;
  font-weight: 800;
  color: #B74B6E;
  margin-bottom: 1mm;
}
.note-text {
  font-size: 8.2pt;
  line-height: 1.5;
  color: #374151;
}
.stage-a-right { flex: 1; }
.concept-header {
  display: flex;
  align-items: center;
  gap: 2.5mm;
  margin-bottom: 1.5mm;
}
.concept-code {
  background: #8C5A3C;
  color: #FFF;
  font-size: 11pt;
  font-weight: 900;
  padding: 1mm 2.8mm;
  border-radius: 2mm;
}
.concept-title {
  font-size: 13pt;
  font-weight: 900;
  color: #3D2415;
}
.concept-links {
  font-size: 8.2pt;
  color: #8C5A3C;
  font-weight: 600;
  margin-bottom: 2.5mm;
}
.concept-box {
  background: #FBF6EE;
  border: 0.45mm solid #B5957D;
  border-radius: 3.5mm;
  padding: 3.8mm 4.5mm;
}
.rule-item { margin-bottom: 3mm; }
.rule-item:last-child { margin-bottom: 0; }
.rule-heading {
  font-size: 9.4pt;
  font-weight: 800;
  color: #7A482B;
  margin-bottom: 1mm;
}
.rule-body {
  font-size: 9pt;
  line-height: 1.55;
  color: #2B3238;
}
.rule-example {
  margin-top: 1.5mm;
  background: #FFFFFF;
  border-left: 1mm solid #E5A93C;
  padding: 1.6mm 3mm;
  font-size: 9.2pt;
  line-height: 1.6;
}
.concept-svg { margin-top: 2.5mm; text-align: center; }

.stage-a-divider {
  display: flex;
  align-items: center;
  margin: 4mm 0 4mm 0;
  border-bottom: 0.5mm solid #E5A93C;
}
.stage-a-divider span {
  background: #E5A93C;
  color: #FFFFFF;
  font-size: 8.8pt;
  font-weight: 800;
  padding: 1mm 3.5mm;
  border-radius: 2mm 2mm 0 0;
}
.stage-a-drills {
  display: flex;
  flex-direction: column;
  gap: 3.5mm;
}
.sub-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3.8mm 8mm;
  margin-top: 2.5mm;
  padding-left: 3mm;
}
.sub-item {
  font-family: "Noto Serif KR", "Batang", serif;
  font-size: 10.5pt;
  line-height: 1.75;
  padding-bottom: 2.6mm;
  border-bottom: 0.2mm dashed #E2E8F0;
}
.sub-lbl { font-family: "Noto Sans KR", sans-serif; font-size: 9pt; font-weight: 700; color: #8C5A3C; margin-right: 1.5mm; }

/* 2-Column Layout (Stage B & C) */
.two-col-body {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0;
  height: 250mm;
}
.col-half {
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  gap: 3.2mm;
}
.col-half:first-child {
  padding-right: 4.2mm;
  border-right: 0.35mm solid #C7CBD1;
}
.col-half:last-child {
  padding-left: 4.2mm;
}
.stage-c .col-half {
  justify-content: space-between;
  padding-bottom: 12mm;
}

/* Type Summary Box */
.type-box {
  background: #F3F8EE;
  border: 0.42mm solid #9CC684;
  border-radius: 3mm;
  padding: 2.8mm 3.2mm;
  margin-bottom: 1.5mm;
}
.type-box.focus-box {
  background: #FDF2F3;
  border-color: #E58C94;
}
.type-box-head {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 1.5mm;
  margin-bottom: 1mm;
}
.type-pill {
  background: #6BB045;
  color: #FFFFFF;
  font-size: 8.2pt;
  font-weight: 800;
  padding: 0.6mm 2mm;
  border-radius: 2mm;
}
.focus-box .type-pill { background: #DF6B77; }
.type-title {
  font-size: 9pt;
  font-weight: 800;
  color: #24471E;
}
.focus-box .type-title { color: #8F2B38; }
.type-ref {
  font-size: 7.5pt;
  color: #6B7280;
  margin-bottom: 1.2mm;
}
.type-bullets {
  margin: 0 0 1.4mm 0;
  padding-left: 4mm;
  font-size: 8.1pt;
  line-height: 1.5;
  color: #2B3238;
}
.type-example {
  background: #FFFFFF;
  border-radius: 1.8mm;
  padding: 1.4mm 2.2mm;
  font-size: 8.2pt;
  line-height: 1.55;
  border-left: 0.8mm solid #6BB045;
}
.focus-box .type-example { border-left-color: #DF6B77; }

/* Problem Cards */
.problem-card {
  display: flex;
  flex-direction: column;
}
.problem-b {
  padding-bottom: 3.5mm;
  flex: 1;
}
.problem-c {
  padding-bottom: 18mm;
  min-height: 108mm;
}
.prob-head {
  display: flex;
  align-items: center;
  gap: 1.5mm;
  margin-bottom: 1.2mm;
}
.prob-num {
  font-size: 12.5pt;
  font-weight: 900;
  letter-spacing: -0.5px;
  line-height: 1;
}
.num-a { color: #8C5A3C; }
.num-b { color: #3D7A32; }
.num-focus { color: #B94857; }
.num-c { color: #2E4E7E; }

.diff-badge {
  font-size: 7pt;
  font-weight: 800;
  color: #FFFFFF;
  padding: 0.4mm 1.4mm;
  border-radius: 1.2mm;
}
.diff-bminus { background: #8B9E87; }
.diff-b0 { background: #6E8577; }
.diff-bplus { background: #C94B76; }

.tag-badge {
  font-size: 7pt;
  font-weight: 700;
  color: #FFFFFF;
  padding: 0.4mm 1.6mm;
  border-radius: 1.5mm;
}
.badge-rep { background: #D96652; }
.badge-narrative { background: #7E5B9A; }
.badge-olympiad { background: #6C4D8C; }
.badge-inter { background: #3B8A9E; }
.badge-focus { background: #DF6B77; }
.badge-literacy { background: #4F8A5B; }
.badge-default { background: #64748B; }

.prob-stem {
  font-family: "Noto Serif KR", "Batang", serif;
  font-size: 9.7pt;
  line-height: 1.68;
  color: #1A1E24;
  word-break: keep-all;
}
.prob-svg {
  margin: 2mm 0 1.5mm 0;
  display: flex;
  justify-content: center;
}
.cond-box {
  margin: 2mm 0;
  border: 0.35mm solid #6C4D8C;
  border-radius: 2mm;
  padding: 2mm 3mm;
  background: #FAF8FC;
  font-size: 8.8pt;
}
.cond-title {
  font-size: 8pt;
  font-weight: 800;
  color: #6C4D8C;
  margin-bottom: 1mm;
}
.cond-box ul {
  margin: 0;
  padding-left: 4mm;
  line-height: 1.65;
}
.narrative-box {
  margin-top: 2mm;
  background: #FAFAFC;
  border: 0.3mm solid #D5D9E2;
  border-radius: 2mm;
  padding: 2mm 2.5mm;
}
.narrative-row { margin-bottom: 2.5mm; }
.narrative-row:last-child { margin-bottom: 0; }
.narrative-step {
  font-size: 7.6pt;
  font-weight: 700;
  color: #7E5B9A;
}
.narrative-line {
  height: 7mm;
  border-bottom: 0.25mm solid #BFC4CC;
}
.ans-line {
  margin-top: auto;
  padding-top: 3mm;
  text-align: right;
  font-size: 9pt;
  color: #4B5563;
}
.ans-bracket { font-family: "Noto Sans KR", sans-serif; color: #6B7280; }
.ans-unit { margin-left: 1mm; font-weight: 600; color: #1F242B; }

/* Closing Page */
.closing-card {
  border: 0.6mm solid #7C8EC4;
  border-radius: 4mm;
  padding: 7mm;
  background: #FAFCFF;
}
.closing-badge {
  display: inline-block;
  background: #4D5F96;
  color: #FFF;
  font-size: 8.5pt;
  font-weight: 800;
  padding: 1mm 3mm;
  border-radius: 2mm;
  margin-bottom: 2.5mm;
}
.closing-title {
  margin: 0 0 2mm 0;
  font-size: 18pt;
  font-weight: 900;
  color: #2E4E7E;
}
.closing-inst {
  font-size: 10pt;
  line-height: 1.6;
  color: #374151;
  margin: 0 0 6mm 0;
}
.closing-svg { margin: 4mm 0 8mm 0; }
.closing-stamp-box {
  border-top: 0.4mm dashed #7C8EC4;
  padding-top: 5mm;
}
.stamp-title { font-size: 10pt; font-weight: 800; color: #4D5F96; margin-bottom: 3mm; }
.stamp-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 9.5pt;
  color: #374151;
}
.stamp-circle {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 24mm;
  height: 24mm;
  border-radius: 50%;
  border: 0.6mm dashed #DF6B77;
  color: #DF6B77;
  font-size: 8.5pt;
  font-weight: 800;
}

/* Solutions Booklet */
.sol-banner {
  background: #EEF1F9;
  border: 0.5mm solid #7C8EC4;
  border-radius: 3mm;
  padding: 4.5mm 5.5mm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 4.5mm;
}
.sol-banner-sub { font-size: 8.2pt; font-weight: 700; color: #4D5F96; margin-bottom: 1mm; }
.sol-banner-title { margin: 0; font-size: 15.5pt; font-weight: 900; color: #1F2937; }
.sol-banner-pill {
  background: #4D5F96;
  color: #FFF;
  font-size: 9pt;
  font-weight: 800;
  padding: 1.5mm 3.5mm;
  border-radius: 2mm;
}
.qa-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.4mm 6mm;
}
.qa-row {
  display: flex;
  align-items: baseline;
  gap: 2mm;
  padding: 0.85mm 1.5mm;
  border-bottom: 0.2mm solid #E5E7EB;
  font-size: 8.1pt;
  line-height: 1.42;
}
.qa-num { font-weight: 800; color: #2E4E7E; min-width: 7mm; }
.qa-pg { font-size: 7pt; color: #94A3B8; min-width: 9mm; }
.qa-ans { flex: 1; color: #1F242B; }
.qa-closing-box {
  margin-top: 4mm;
  background: #F2F8FD;
  border: 0.35mm solid #7C8EC4;
  border-radius: 2.5mm;
  padding: 2.5mm 3.5mm;
  font-size: 8.6pt;
}
.sol-two-col {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0;
  height: 250mm;
}
.sol-card {
  padding-bottom: 2.4mm;
  border-bottom: 0.2mm solid #E5E7EB;
}
.sol-card-head {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 1.5mm;
  margin-bottom: 1mm;
}
.sol-num { font-size: 9.5pt; font-weight: 900; color: #2E4E7E; }
.sol-src { font-size: 7.2pt; color: #6B7280; }
.sol-ans-pill {
  margin-left: auto;
  background: #EFF4FA;
  border: 0.25mm solid #93B4DB;
  color: #1E3A5F;
  font-size: 7.8pt;
  font-weight: 700;
  padding: 0.3mm 1.8mm;
  border-radius: 1.5mm;
}
.sol-body {
  font-size: 8.2pt;
  line-height: 1.62;
  color: #2B3238;
  word-break: keep-all;
}
.sol-closing-card {
  background: #F8FAFD;
  padding: 2.5mm;
  border: 0.3mm solid #CBD5E1;
  border-radius: 2mm;
  margin-top: 2mm;
}

/* Photorealistic Editorial Illustrations */
.concept-side-photo {
  margin-top: 2mm;
  border-radius: 2.5mm;
  overflow: hidden;
  border: 0.35mm solid #D7B9A5;
  background: #FFFFFF;
}
.concept-side-photo img {
  width: 100%;
  height: 23mm;
  object-fit: cover;
  display: block;
}
.side-photo-cap {
  font-size: 7.2pt;
  font-weight: 700;
  color: #8C5A3C;
  text-align: center;
  padding: 1mm 1.5mm;
  background: #FBF6EE;
}
.prob-photo {
  margin: 1.8mm auto 1.4mm auto;
  border-radius: 2.2mm;
  overflow: hidden;
  border: 0.35mm solid #CBD5E1;
  background: #F8FAFC;
}
.prob-photo-b { width: 68mm; height: 27mm; }
.prob-photo-c { width: 100%; height: 37mm; }
.prob-photo img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

/* Closing Page Photo Overlay Board (PAGE_034) */
.closing-photo-board {
  position: relative;
  width: 100%;
  height: 112mm;
  border-radius: 3.5mm;
  overflow: hidden;
  border: 0.5mm solid #7C8EC4;
  margin: 4mm 0 7mm 0;
}
.closing-bg-img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.closing-overlay {
  position: relative;
  z-index: 2;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 6mm 5mm;
  background: linear-gradient(180deg, rgba(255,255,255,0.22) 0%, rgba(255,255,255,0.06) 50%, rgba(16,42,67,0.18) 100%);
}
.closing-row-top, .closing-row-bot {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  gap: 2.5mm;
}
.buoy-card {
  background: rgba(255,255,255,0.95);
  border: 0.45mm solid #4A6FA5;
  border-radius: 2.5mm;
  padding: 2mm 1.5mm 2.5mm 1.5mm;
  text-align: center;
  position: relative;
  box-shadow: 0 2px 5px rgba(0,0,0,0.12);
}
.buoy-idx {
  display: block;
  font-size: 8pt;
  font-weight: 800;
  color: #4A6FA5;
  margin-bottom: 1mm;
}
.buoy-math { font-size: 9pt; color: #1F242B; }
.buoy-dot {
  position: absolute;
  bottom: -2.2mm;
  left: 50%;
  transform: translateX(-50%);
  width: 3mm;
  height: 3mm;
  border-radius: 50%;
  background: #4A6FA5;
  border: 0.5mm solid #FFFFFF;
}
.closing-mid-hint {
  align-self: center;
  background: rgba(255,255,255,0.9);
  color: #2E4E7E;
  font-size: 9pt;
  font-weight: 800;
  padding: 1.5mm 4.5mm;
  border-radius: 4mm;
  box-shadow: 0 1px 4px rgba(0,0,0,0.12);
}
.fish-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1.5mm;
}
.fish-dot {
  width: 3mm;
  height: 3mm;
  border-radius: 50%;
  background: #DF6B77;
  border: 0.5mm solid #FFFFFF;
}
.fish-pill {
  width: 100%;
  background: rgba(255,255,255,0.95);
  border: 0.45mm solid #DF6B77;
  border-radius: 5mm;
  padding: 2.2mm 2mm;
  text-align: center;
  box-shadow: 0 2px 5px rgba(0,0,0,0.14);
}
.fish-idx { font-size: 8pt; font-weight: 800; color: #B94857; margin-right: 1.5mm; }
.fish-val { font-size: 12pt; font-weight: 900; color: #1F242B; }

/* KaTeX fine tuning for crisp elementary textbook fractions */
.katex { font-size: 1.03em; }
`;

function wrapHtml(title, bodyHtml) {
  return `<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <title>${escapeHtml(title)}</title>
  <link rel="stylesheet" href="${KATEX_CSS_REL}" />
  <style>${SHARED_CSS}</style>
</head>
<body>
${bodyHtml}
</body>
</html>`;
}

// 1. Build Solutions first so we get exact page numbers for Textbook running headers
const allProblems = collectAllProblems();
const { solPagesHtml, solPageCount, solRefMap } = buildSolutionsHtml(allProblems);

// 2. Build 28-page Main Textbook
const textbookPagesHtml = dataset.pages.map((p) => renderTextbookPage(p, solRefMap)).join('\n');

const textbookOut = path.join(DIST_DIR, 'math62_unit1_textbook.html');
const solutionsOut = path.join(DIST_DIR, 'math62_unit1_solutions.html');

fs.writeFileSync(textbookOut, wrapHtml('초등수학 6-2 — 1. 분수의 나눗셈 (본책)', textbookPagesHtml), 'utf-8');
fs.writeFileSync(solutionsOut, wrapHtml('초등수학 6-2 — 1. 분수의 나눗셈 (정답 및 풀이)', solPagesHtml), 'utf-8');

console.log(`Generated Textbook HTML: ${textbookOut} (${dataset.pages.length} pages)`);
console.log(`Generated Solutions HTML: ${solutionsOut} (${solPageCount} pages)`);
