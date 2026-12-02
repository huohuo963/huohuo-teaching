# -*- coding: utf-8 -*-
"""八上第 16 章模型生成器：共享 CSS、通用 JS 与页面骨架（章名由页面参数注入）。"""

CSS = r"""
  :root {
    --bg: #f5efe2; --paper: #efe6d1; --panel: #fffdf8;
    --ink: #2b2419; --ink2: #5f5443; --ink3: #96886f;
    --line: #e0d5be; --line-soft: #ece3d0;
    --brand: #a3541f; --brand-deep: #83401a; --ochre: #b9863c; --orange: #cd6a2e;
    --ok: #4f6b3a; --err: #a33b24;
    --serif: "Noto Serif SC", "Source Han Serif SC", "Songti SC", STSong, SimSun, Georgia, serif;
    --sans: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", system-ui, sans-serif;
    --radius: 12px;
  }
  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  html, body { margin: 0; }
  body { background: var(--bg); color: var(--ink); font-family: var(--sans); font-size: 16px; line-height: 1.65; -webkit-font-smoothing: antialiased; }
  button, input, select, textarea { font: inherit; color: inherit; }
  button, summary { -webkit-tap-highlight-color: transparent; }
  :focus-visible { outline: 2px solid var(--brand); outline-offset: 2px; }

  .bar { position: sticky; top: 0; z-index: 40; display: flex; align-items: center; gap: 10px; padding: 8px 18px; background: rgba(245,239,226,.96); border-bottom: 1px solid var(--line); font-size: 13px; flex-wrap: wrap; }
  .bar__back { color: var(--brand); font-weight: 600; text-decoration: none; }
  .bar__crumb { color: var(--ink3); }
  .bar__tools { margin-left: auto; display: flex; gap: 6px; flex-wrap: wrap; }
  .tool-btn { padding: 5px 11px; border: 1px solid var(--line); border-radius: 999px; background: var(--panel); font-size: 12px; color: var(--ink2); cursor: pointer; }
  .tool-btn:hover, .tool-btn[aria-pressed="true"] { border-color: var(--brand); color: var(--brand); }

  main { max-width: 1080px; margin: 0 auto; padding: 28px 22px 72px; }
  .hero { padding: 8px 0 4px; }
  .eyebrow { margin: 0 0 8px; font-size: 12px; letter-spacing: .16em; color: var(--brand); }
  h1 { margin: 0; font-family: var(--serif); font-size: 36px; line-height: 1.3; letter-spacing: .02em; }
  h1 small { display: block; margin-top: 8px; font-family: var(--sans); font-size: 15px; font-weight: 400; color: var(--ink2); }
  .badges { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 16px; }
  .badge { padding: 3px 10px; border: 1px solid var(--line); border-radius: 999px; background: var(--panel); font-size: 12px; color: var(--ink2); }
  .badge--brand { border-color: rgba(163,84,31,.35); color: var(--brand); }
  .goal { margin: 20px 0 0; padding: 14px 18px; border-left: 3px solid var(--brand); background: #fbf5e8; font-family: var(--serif); font-size: 19px; color: var(--ink); }

  section { margin-top: 40px; scroll-margin-top: 74px; }
  .sec-head { display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; }
  .sec-no { font-family: var(--serif); font-size: 13px; letter-spacing: .12em; color: var(--brand); }
  h2 { margin: 0; font-family: var(--serif); font-size: 23px; line-height: 1.4; }
  .sec-sub { margin: 6px 0 0; font-size: 14px; color: var(--ink3); }
  .card { margin-top: 16px; padding: 20px 22px; background: var(--panel); border: 1px solid var(--line); border-radius: var(--radius); }
  .card p { margin: 0; }
  .card p + p { margin-top: 10px; }
  .card b { color: var(--brand-deep); }
  .note { margin-top: 12px !important; font-size: 13.5px; color: var(--ink2); }
  .note b { color: var(--brand-deep); }
  .definition { font-family: var(--serif); font-size: 23px; line-height: 1.8; }
  .definition mark { background: #f3dfc0; color: var(--brand-deep); padding: 0 3px; }
  .is-hidden { display: none !important; }

  .btn { padding: 9px 16px; border: 1px solid var(--line); border-radius: 999px; background: var(--panel); font-size: 13.5px; cursor: pointer; min-height: 40px; }
  .btn:hover { border-color: var(--brand); color: var(--brand); }
  .btn.btn--primary { background: var(--brand); border-color: var(--brand); color: #fff8ec; }
  .btn.btn--primary:hover { background: var(--brand-deep); border-color: var(--brand-deep); color: #fff8ec; }
  .btn.btn--primary:active { background: var(--brand-deep); border-color: var(--brand-deep); color: #fff8ec; }
  .btn.btn--primary:focus-visible { outline: 2px solid var(--brand-deep); outline-offset: 3px; }
  .btn:disabled, .btn[aria-disabled="true"] { background: var(--paper); border-color: var(--line); color: var(--ink2); cursor: default; }
  .btn.btn--primary:disabled { background: #cbb994; border-color: #cbb994; color: #3f3526; }
  .preset-row { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }

  .readout { margin-top: 10px; padding: 12px 14px; border-radius: 8px; background: #fbf5e8; font-family: var(--serif); font-size: 20px; text-align: center; color: var(--brand-deep); }
  .readout small { display: block; margin-top: 4px; font-family: var(--sans); font-size: 12.5px; color: var(--ink2); }
  .readout.is-bad { background: #fbeee9; color: var(--err); }
  .slider-row { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; margin-top: 12px; }
  .slider-row label { font-size: 13px; color: var(--ink2); min-width: 96px; }
  .slider-row input[type="range"] { flex: 1 1 200px; min-width: 150px; accent-color: var(--brand); height: 32px; }
  .slider-val { font-family: var(--serif); font-size: 17px; color: var(--brand-deep); min-width: 88px; text-align: right; }

  .accordion { margin-top: 14px; border-top: 1px solid var(--line); }
  .acc-item { border-bottom: 1px solid var(--line); }
  .acc-item > summary { display: flex; align-items: flex-start; gap: 10px; padding: 14px 4px; cursor: pointer; list-style: none; font-size: 15px; font-weight: 500; min-height: 44px; }
  .acc-item > summary::-webkit-details-marker { display: none; }
  .acc-item > summary::before { content: "+"; flex: 0 0 18px; font-family: var(--serif); font-size: 18px; color: var(--brand); }
  .acc-item[open] > summary::before { content: "−"; }
  .acc-body { padding: 0 0 16px 28px; font-size: 14px; color: var(--ink2); }
  .acc-body p { margin: 0; }
  .acc-body p + p { margin-top: 8px; }
  .acc-body b { color: var(--brand-deep); }

  .work { display: block; margin-top: 8px; padding-left: 12px; border-left: 2px solid var(--line); font-family: var(--serif); font-size: 19px; line-height: 1.9; color: var(--ink); }
  .work mark { background: #f3dfc0; color: var(--brand-deep); padding: 0 2px; }

  .mis-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 16px; }
  .mis { padding: 14px 16px; border: 1px solid var(--line); border-left: 3px solid var(--orange); border-radius: 8px; background: var(--panel); }
  .mis__wrong { font-size: 12px; color: var(--brand); letter-spacing: .06em; }
  .mis h3 { margin: 4px 0 8px; font-family: var(--serif); font-size: 17px; }
  .mis p { margin: 0; font-size: 13.5px; color: var(--ink2); }
  .mis p b { color: var(--ink); }

  .quiz { margin-top: 16px; display: grid; gap: 12px; }
  .q { padding: 16px 18px; border: 1px solid var(--line); border-radius: 10px; background: var(--panel); }
  .q__stem { margin: 0; font-size: 15px; font-weight: 600; }
  .q__opts { display: grid; gap: 8px; margin-top: 10px; }
  .q__opts button { padding: 9px 12px; border: 1px solid var(--line); border-radius: 8px; background: #fff; text-align: left; font-size: 14px; cursor: pointer; min-height: 42px; }
  .q__opts button:hover { border-color: var(--ochre); }
  .q__opts button.is-ok { border-color: var(--ok); background: #f0f4ea; }
  .q__opts button.is-bad { border-color: var(--err); background: #fbeee9; }
  .q__opts button.is-locked { cursor: default; }
  .q__fb { display: none; margin-top: 10px; padding: 10px 12px; border-radius: 8px; background: #fbf5e8; font-size: 13.5px; color: var(--ink2); }
  .q__fb.is-open { display: block; }
  .q__fb b { color: var(--brand-deep); }
  .quiz__bar { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 12px; font-size: 13px; color: var(--ink3); }
  .quiz__bar button { margin-left: auto; }

  .conclusion { margin-top: 16px; padding: 18px 20px; border: 1px solid rgba(163,84,31,.28); border-radius: 10px; background: #fbf5e8; font-family: var(--serif); font-size: 18px; line-height: 1.8; }
  .conclusion b { color: var(--brand-deep); }
  .transfer { margin-top: 10px !important; font-family: var(--sans); font-size: 13.5px; color: var(--ink2); }
  .exam { margin-top: 12px; padding: 12px 14px; border: 1px dashed var(--ochre); border-radius: 8px; background: #fffdf8; font-family: var(--sans); font-size: 13.5px; color: var(--ink2); }
  .exam b { color: var(--ink); }

  footer { max-width: 1080px; margin: 0 auto; padding: 0 22px 42px; font-size: 12px; color: var(--ink3); line-height: 1.9; }
  footer .foot-line { border-top: 1px solid var(--line); padding-top: 14px; display: flex; gap: 8px 20px; flex-wrap: wrap; }

  .teacher { position: fixed; top: 0; right: 0; bottom: 0; z-index: 70; width: min(420px, 92vw); padding: 22px 22px 40px; overflow-y: auto; background: #fffdf8; border-left: 1px solid var(--line); transform: translateX(104%); transition: transform .22s ease; }
  .teacher.is-open { transform: translateX(0); }
  .teacher h2 { font-size: 20px; }
  .teacher h3 { margin: 22px 0 6px; font-size: 14px; letter-spacing: .08em; color: var(--brand); }
  .teacher p, .teacher li { font-size: 13.5px; color: var(--ink2); }
  .teacher ol { padding-left: 20px; margin: 6px 0 0; }
  .teacher li { margin-top: 7px; }
  .teacher .tool-btn { float: right; }

  body.is-projector { font-size: 20px; }
  body.is-projector main { max-width: 1240px; }
  body.is-projector h1 { font-size: 46px; }
  body.is-projector h2 { font-size: 30px; }
  body.is-projector .goal { font-size: 24px; }
  body.is-projector .definition { font-size: 32px; }
  body.is-projector .readout { font-size: 26px; }
  body.is-projector .card, body.is-projector .q { padding: 24px 26px; }
  body.is-projector .mis p, body.is-projector .acc-body, body.is-projector .q__stem { font-size: 18px; }
  body.is-projector .bar__crumb, body.is-projector .badge { display: none; }

  .embed .bar { display: none; }
  .embed main { padding-top: 20px; }
  .embed .hero .eyebrow, .embed .hero h1 { display: none; }
  .embed .hero .badges { margin-top: 0; }

  /* —— 第 6 章新增：几何画布、镜像表、证明三列、分层、填空 —— */
  .stage { margin-top: 14px; padding: 8px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .stage svg { display: block; width: 100%; height: auto; touch-action: none; }
  .stage--tall svg { max-height: 420px; }
  .stage-cap { margin: 4px 6px 2px; font-size: 12.5px; color: var(--ink3); }
  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
  .grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
  .grid2 > .card, .grid3 > .card { margin-top: 0; }
  .mt { margin-top: 12px; }
  .pick { display: flex; gap: 6px; flex-wrap: wrap; margin-top: 8px; align-items: center; }
  .pick button { padding: 6px 11px; border: 1px solid var(--line); border-radius: 999px; background: #fff; font-size: 12.5px; cursor: pointer; min-height: 36px; }
  .pick button:hover { border-color: var(--ochre); }
  .pick button.is-ok { border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  .pick button.is-bad { border-color: var(--err); background: #fbeee9; color: var(--err); }
  .pick button.is-locked { cursor: default; }
  .pick__fb { display: none; flex-basis: 100%; margin-top: 4px; padding: 8px 10px; border-radius: 7px; background: #fbf5e8; font-size: 13px; color: var(--ink2); }
  .pick__fb.is-open { display: block; }
  .pick__fb b { color: var(--brand-deep); }
  .qline { font-family: var(--serif); font-size: 16.5px; line-height: 1.9; }
  .qline + .pick { margin-top: 6px; }

  .chips { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .chip { padding: 7px 12px; border: 1px solid var(--line); border-radius: 999px; background: #fff; font-size: 13px; cursor: pointer; min-height: 38px; }
  .chip.is-on { background: var(--brand); border-color: var(--brand); color: #fff8ec; }
  .chip:hover { border-color: var(--brand); }

  .mirror { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13.5px; }
  .mirror th, .mirror td { border: 1px solid var(--line); padding: 8px 10px; text-align: left; vertical-align: top; }
  .mirror th { background: #f7efdd; font-weight: 600; font-size: 12.5px; letter-spacing: .04em; }
  .mirror td b { color: var(--brand-deep); }
  .mirror td.dim { color: var(--ink3); }

  .proof { margin-top: 10px; border: 1px solid var(--line); border-radius: 8px; overflow: hidden; }
  .proof__row { display: grid; grid-template-columns: 1.1fr 1.1fr .9fr; }
  .proof__row > div { padding: 8px 10px; font-family: var(--serif); font-size: 16px; border-bottom: 1px solid var(--line-soft); }
  .proof__row:last-child > div { border-bottom: 0; }
  .proof__row--head > div { font-family: var(--sans); font-size: 12px; letter-spacing: .1em; color: var(--brand); background: #f7efdd; }

  .ladder { margin-top: 12px; }
  .ladder__tabs { display: flex; gap: 6px; flex-wrap: wrap; }
  .ladder__tab { padding: 7px 12px; border: 1px solid var(--line); border-radius: 8px; background: #fff; font-size: 13px; cursor: pointer; min-height: 38px; }
  .ladder__tab.is-on { border-color: var(--brand); color: var(--brand); background: #fbf5e8; font-weight: 600; }
  .ladder__panel { display: none; margin-top: 12px; padding: 12px 14px; border: 1px dashed var(--line); border-radius: 9px; background: #fffdf8; }
  .ladder__panel.is-on { display: block; }
  .ladder__panel > p:first-child { margin-top: 0; }
  .ladder__panel p { margin: 0; font-size: 14px; color: var(--ink2); }
  .ladder__panel p + p { margin-top: 8px; }

  select.blank { display: inline-block; min-width: 96px; max-width: 210px; padding: 2px 6px; margin: 0 3px; border: 1px dashed var(--ochre); border-radius: 6px; background: #fffdf5; font-family: var(--sans); font-size: 13px; color: var(--brand-deep); }
  select.blank.is-ok { border-style: solid; border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  select.blank.is-bad { border-style: solid; border-color: var(--err); background: #fbeee9; color: var(--err); }
  .blankwrap { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
  .blankwrap button { padding: 6px 10px; border: 1px solid var(--line); border-radius: 7px; background: #fff; font-size: 12.5px; cursor: pointer; min-height: 36px; }
  .blankwrap button.is-ok { border-color: var(--ok); background: #f0f4ea; }
  .blankwrap button.is-bad { border-color: var(--err); background: #fbeee9; }

  textarea.write { width: 100%; min-height: 118px; padding: 10px 12px; margin-top: 8px; border: 1px solid var(--line); border-radius: 8px; background: #fff; font-family: var(--serif); font-size: 15px; line-height: 1.85; resize: vertical; }
  .checklist { margin: 8px 0 0; padding-left: 18px; font-size: 13px; color: var(--ink2); }
  .checklist li { margin-top: 4px; }
  .checklist li.is-ok { color: var(--ok); }
  .checklist li.is-miss { color: var(--err); }
  .ref { display: none; margin-top: 10px; padding: 10px 12px; border-left: 2px solid var(--ochre); border-radius: 0 8px 8px 0; background: #fbf5e8; font-family: var(--serif); font-size: 15.5px; line-height: 1.95; }
  .ref.is-open { display: block; }

  .wrongproof { padding: 12px 14px; border: 1px solid var(--line); border-left: 3px solid var(--err); border-radius: 8px; background: #fff; margin-top: 10px; }
  .wrongproof .wp-t { font-size: 12px; color: var(--ink3); letter-spacing: .05em; }
  .wrongproof .wp-b { font-family: var(--serif); font-size: 15px; line-height: 1.9; margin: 4px 0 2px; }

  .net-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(96px, 1fr)); gap: 8px; margin-top: 10px; }
  .net-cell { border: 1px solid var(--line); border-radius: 8px; background: #fff; padding: 4px; }
  .net-cell svg { display: block; width: 100%; height: auto; }
  .net-cell small { display: block; text-align: center; font-size: 11px; color: var(--ink3); }

  .legend { display: flex; gap: 12px; flex-wrap: wrap; font-size: 12.5px; color: var(--ink2); margin-top: 8px; }
  .legend i { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 4px; vertical-align: -1px; }
  .tag { display: inline-block; padding: 1px 7px; border-radius: 999px; background: #f3dfc0; color: var(--brand-deep); font-size: 12px; }
  .tag--ok { background: #e4ecdb; color: var(--ok); }
  .tag--bad { background: #f6e0d8; color: var(--err); }

  .calc { display: grid; gap: 8px; grid-template-columns: 1fr 1fr; margin-top: 10px; }
  .calc label { display: block; font-size: 13px; color: var(--ink2); }
  .calc input { width: 100%; padding: 8px 10px; border: 1px solid var(--line); border-radius: 8px; background: #fff; }
  .steps { margin-top: 10px; font-family: var(--serif); font-size: 16.5px; line-height: 2; }
  .steps span { display: block; }
  .steps .dim { color: var(--ink3); font-size: 14px; font-family: var(--sans); }

  .stat-row { display: flex; gap: 10px; flex-wrap: wrap; margin-top: 10px; }
  .stat { flex: 1 1 120px; padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; }
  .stat b { display: block; font-family: var(--serif); font-size: 24px; color: var(--brand-deep); }
  .stat small { font-size: 12px; color: var(--ink3); }

  .opt-row { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 8px; }
  .opt-row button { padding: 7px 12px; border: 1px solid var(--line); border-radius: 8px; background: #fff; font-size: 13px; cursor: pointer; min-height: 38px; }
  .opt-row button.is-on { border-color: var(--brand); color: var(--brand); background: #fbf5e8; }

  /* —— 第 7 章新增：三线八角、判定性质镜像、图例 —— */
  .mirror--strong th { background: #f0e2c4; }
  .mirror--strong td:first-child { font-weight: 600; color: var(--brand-deep); }
  .tri-legend { display: flex; gap: 14px; flex-wrap: wrap; margin-top: 8px; font-size: 13px; color: var(--ink2); }
  .tri-legend span { display: inline-flex; align-items: center; gap: 5px; }
  .tri-legend i { display: inline-block; width: 18px; height: 4px; border-radius: 2px; }
  .svg-key { margin-top: 6px; font-size: 12.5px; color: var(--ink3); }
  .side-note { margin-top: 10px; padding: 10px 12px; border-left: 2px solid var(--ochre); background: #fbf5e8; font-size: 13.5px; color: var(--ink2); }
  .side-note b { color: var(--brand-deep); }
  .cond { display: inline-block; padding: 0 6px; border-radius: 5px; background: #f3dfc0; color: var(--brand-deep); font-size: 13px; }

  @media (max-width: 760px) {
    main { padding: 22px 16px 60px; }
    h1 { font-size: 29px; }
    .definition { font-size: 21px; }
    .mis-grid, .grid2, .grid3 { grid-template-columns: 1fr; }
    .bar { padding: 8px 12px; }
    .bar__crumb { display: none; }
    .teacher { width: 100vw; }
    .tool-btn, .btn { min-height: 44px; }
    .proof__row { grid-template-columns: 1fr; }
    .proof__row > div { border-bottom: 0; padding: 4px 10px; }
    .proof__row--head { display: none; }
    .proof__row { border-bottom: 1px solid var(--line); padding: 6px 0; }
    .proof__row > div::before { content: attr(data-l); display: inline-block; width: 44px; color: var(--brand); font-family: var(--sans); font-size: 12px; }
  }

  @media (prefers-reduced-motion: reduce) {
    html { scroll-behavior: auto; }
    .teacher { transition: none; }
  }

  @media print {
    .bar, .teacher, .tool-btn, .btn, .preset-row, .quiz__bar, .ladder__tabs { display: none !important; }
    body { background: #fff; font-size: 11pt; }
    main { max-width: none; padding: 0; }
    section { break-inside: avoid; }
    .card, .mis, .q, .conclusion, .stage { border-color: #bbb; background: #fff; }
    .q__fb, .ladder__panel, .ref { display: block !important; }
    .ladder__panel { border: 0; }
    footer { padding: 0; }
  }
"""

CH9_CSS = r"""
  /* —— 第 9 章：方格纸、坐标读数、地点标签 —— */
  .stage svg { max-height: 520px; }
  .stage--plane svg { max-height: 480px; }
  .cards { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .cards button { padding: 8px 13px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-family: var(--serif); font-size: 16px; cursor: pointer; min-height: 40px; }
  .cards button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .cards button:hover { border-color: var(--ochre); }
  .readgrid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 10px; }
  .readgrid .cell { padding: 9px 10px; border: 1px solid var(--line); border-radius: 8px; background: #fff; }
  .readgrid .cell small { display: block; font-size: 11.5px; color: var(--ink3); letter-spacing: .04em; }
  .readgrid .cell b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 19px; color: var(--brand-deep); }
  .readgrid .cell.is-off b { color: var(--ink3); font-size: 15px; font-family: var(--sans); }
  .coordlist { margin-top: 10px; font-family: var(--serif); font-size: 17px; line-height: 1.95; }
  .coordlist span { display: inline-block; min-width: 128px; }
  .coordlist b { color: var(--brand-deep); }
  .toolgrid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 10px; max-width: 380px; }
  .toolgrid button { padding: 9px 6px; border: 1px solid var(--line); border-radius: 8px; background: #fff; font-size: 14px; cursor: pointer; min-height: 44px; }
  .toolgrid button:hover { border-color: var(--brand); color: var(--brand); }
  .task-line { margin-top: 10px; padding: 10px 12px; border-left: 2px solid var(--ochre); background: #fbf5e8; font-family: var(--serif); font-size: 17px; }
  .task-line b { color: var(--brand-deep); }
  .dotlist { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .dotlist .dot { padding: 6px 11px; border: 1px solid var(--line); border-radius: 999px; background: #fff; font-family: var(--serif); font-size: 14.5px; color: var(--ink3); }
  .dotlist .dot.is-on { border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  .dotlist .dot.is-bad { border-color: var(--err); background: #fbeee9; color: var(--err); }
  @media (max-width: 760px) {
    .readgrid { grid-template-columns: repeat(2, 1fr); }
    .toolgrid { grid-template-columns: repeat(2, 1fr); }
    .stage svg, .stage--plane svg { max-height: 380px; }
  }
"""

CH10_CSS = r"""
  /* —— 第 10 章：方程面板、式子卡、分割条、解点 —— */
  .eqbox { margin-top: 12px; padding: 14px 16px; border: 1px solid var(--line); border-radius: 10px; background: #fffdf8; }
  .eqrow { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; font-family: var(--serif); font-size: 21px; line-height: 2; }
  .eqrow + .eqrow { margin-top: 6px; }
  .eqrow .eqno { flex: 0 0 26px; font-family: var(--sans); font-size: 12px; color: var(--ink3); }
  .eqrow .term { padding: 0 2px; border-radius: 4px; }
  .eqrow .term.is-hot { background: #f3dfc0; color: var(--brand-deep); }
  .eqrow .term.is-gone { text-decoration: line-through; color: var(--ink3); }
  .eqrow .term.is-target { outline: 2px dashed var(--ochre); outline-offset: 2px; cursor: pointer; }
  .eqrow .eqtail { color: var(--brand-deep); font-weight: 600; }
  .chiprow { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 12px; }
  .chip { padding: 8px 14px; border: 1px solid var(--line); border-radius: 999px; background: #fff; font-family: var(--serif); font-size: 18px; cursor: pointer; min-height: 42px; }
  .chip:hover { border-color: var(--ochre); }
  .chip.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); box-shadow: 0 0 0 2px rgba(163,84,31,.12); }
  .chip.is-used { opacity: .45; cursor: default; }
  .steps10 { margin-top: 12px; display: grid; gap: 6px; font-family: var(--serif); font-size: 18px; line-height: 1.9; }
  .steps10 span { display: block; padding-left: 10px; border-left: 2px solid var(--line-soft); color: var(--ink2); }
  .steps10 b { color: var(--brand-deep); }
  .steps10 .is-key { border-left-color: var(--brand); color: var(--ink); }
  .relgrid { display: grid; gap: 8px; margin-top: 10px; }
  .relcard { display: flex; gap: 10px; align-items: flex-start; padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; cursor: pointer; text-align: left; font-size: 14px; min-height: 44px; }
  .relcard:hover { border-color: var(--ochre); }
  .relcard .rc-no { flex: 0 0 22px; font-family: var(--serif); color: var(--brand); }
  .relcard.is-on { border-color: var(--brand); background: #fbf5e8; }
  .relcard.is-off { opacity: .5; }
  .relcard em { display: block; margin-top: 3px; font-style: normal; font-size: 12.5px; color: var(--ink2); }
  .ratio-row { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .ratio-row .cell { flex: 1 1 110px; padding: 9px 11px; border: 1px solid var(--line); border-radius: 8px; background: #fff; }
  .ratio-row .cell small { display: block; font-size: 11.5px; color: var(--ink3); }
  .ratio-row .cell b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 19px; color: var(--brand-deep); }
  .ratio-row .cell.is-hit { border-color: var(--brand); background: #fbf5e8; }
  .solve-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 12px; }
  .solve-slot { padding: 12px; border: 1px dashed var(--line); border-radius: 9px; background: #fff; font-family: var(--serif); font-size: 17px; color: var(--ink3); min-height: 64px; }
  .solve-slot.is-filled { border-style: solid; border-color: var(--brand); background: #fbf5e8; color: var(--ink); }
  .tag-eq { display: inline-block; padding: 1px 8px; border-radius: 6px; background: #f3dfc0; color: var(--brand-deep); font-family: var(--serif); font-size: 15px; }
  .readout span { display: block; }
  .eqcols { display: grid; grid-template-columns: 26px 1fr 1fr 1fr; gap: 4px; align-items: center; margin-top: 10px; font-family: var(--serif); font-size: 20px; line-height: 2; }
  .eqcols .eqno { font-family: var(--sans); font-size: 12px; color: var(--ink3); }
  .eqcols .term.is-gone { text-decoration: line-through; color: var(--ink3); }
  .eqcols .term.is-hit { background: #f3dfc0; color: var(--brand-deep); border-radius: 4px; }
  .casegrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 14px; }
  .case { padding: 10px; border: 1px solid var(--line); border-radius: 9px; background: #fff; text-align: center; }
  .case svg { display: block; width: 100%; height: auto; max-height: 92px; }
  .case b { display: block; margin-top: 6px; font-family: var(--serif); font-size: 15px; }
  .case small { display: block; font-size: 12px; color: var(--ink2); line-height: 1.55; }
  @media (max-width: 760px) {
    .eqrow { font-size: 18px; }
    .eqcols { font-size: 17px; }
    .solve-grid { grid-template-columns: 1fr; }
    .chip { font-size: 16px; }
    .casegrid { grid-template-columns: 1fr; }
  }
"""
CH11_CSS = r"""
  /* —— 第 11 章：数轴、区间带、试验记录、关系卡 —— */
  .numstage { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .numstage svg { display: block; width: 100%; height: auto; touch-action: none; }
  .legend-line { display: flex; gap: 14px; flex-wrap: wrap; margin-top: 8px; font-size: 12.5px; color: var(--ink2); }
  .legend-line span { display: inline-flex; align-items: center; gap: 5px; }
  .legend-line i { display: inline-block; width: 22px; height: 0; border-top: 2px solid var(--brand); }
  .legend-line i.dash { border-top-style: dashed; border-top-color: var(--ochre); }
  .signbox { display: flex; align-items: center; justify-content: center; gap: 14px; margin-top: 12px; font-family: var(--serif); font-size: 28px; flex-wrap: wrap; }
  .signbox .num { min-width: 74px; padding: 4px 10px; border: 1px solid var(--line); border-radius: 8px; background: #fff; text-align: center; }
  .signbox .rel { display: inline-block; min-width: 34px; text-align: center; font-size: 32px; color: var(--brand-deep); transition: transform .18s ease; }
  .signbox .rel.is-flip { transform: rotate(180deg); }
  .log { width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 13px; }
  .log th, .log td { border: 1px solid var(--line); padding: 6px 8px; text-align: center; }
  .log th { background: #f7efdd; font-size: 12px; color: var(--brand-deep); font-weight: 600; }
  .log td.on { background: #fbf5e8; font-weight: 600; color: var(--brand-deep); }
  .log td.no { color: var(--ink3); }
  .opt2 { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .opt2 button { flex: 1 1 130px; padding: 10px 12px; border: 1px solid var(--line); border-radius: 9px; background: #fff; font-size: 14px; cursor: pointer; min-height: 44px; }
  .opt2 button:hover { border-color: var(--ochre); }
  .opt2 button.is-on { border-color: var(--brand); background: #fbf5e8; color: var(--brand-deep); }
  .opt2 button.is-ok { border-color: var(--ok); background: #f0f4ea; }
  .opt2 button.is-bad { border-color: var(--err); background: #fbeee9; }
  .stepbtns { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
  .stepbtns .btn.is-done { border-color: var(--ok); background: #f0f4ea; color: var(--ok); }
  .bandkey { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 6px; font-size: 12px; color: var(--ink3); }
  .bandkey span { display: inline-flex; align-items: center; gap: 5px; }
  .bandkey i { display: inline-block; width: 20px; height: 8px; border-radius: 4px; }
  @media (max-width: 760px) {
    .signbox { font-size: 23px; gap: 8px; }
    .signbox .num { min-width: 62px; }
    .signbox .rel { font-size: 27px; }
    .log { font-size: 12px; }
    .log th, .log td { padding: 5px 4px; }
    .numstage { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .numstage svg { min-width: 560px; }
  }
"""
CH12_CSS = r"""
  /* —— 第 12 章：统计画布、频数表、扇形、抽样网格 —— */
  .statstage { margin-top: 12px; padding: 6px; background: #fffdf8; border: 1px solid var(--line); border-radius: 10px; }
  .statstage svg { display: block; width: 100%; height: auto; touch-action: none; }
  .gridplot { display: grid; gap: 6px; margin-top: 12px; padding: 10px; border: 1px solid var(--line); border-radius: 10px; background: #fffdf8; }
  .gridplot .dotrow { display: flex; flex-wrap: wrap; gap: 4px; }
  .gridplot i { display: block; width: 10px; height: 10px; border-radius: 50%; background: #d8c9ac; }
  .gridplot i.is-in { background: var(--brand); box-shadow: 0 0 0 2px rgba(163,84,31,.18); }
  .gridplot i.is-hit { background: var(--orange); }
  .legend-row { display: flex; gap: 14px; flex-wrap: wrap; margin-top: 8px; font-size: 12.5px; color: var(--ink2); }
  .legend-row span { display: inline-flex; align-items: center; gap: 6px; }
  .legend-row i { display: inline-block; width: 12px; height: 12px; border-radius: 3px; }
  .dtable { width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 13px; }
  .dtable th, .dtable td { border: 1px solid var(--line); padding: 6px 8px; text-align: center; }
  .dtable th { background: #f7efdd; font-size: 12px; color: var(--brand-deep); font-weight: 600; }
  .dtable td.name { text-align: left; }
  .dtable tr.is-hit td { background: #fbf5e8; color: var(--brand-deep); font-weight: 600; }
  .dtable td.num { font-family: var(--serif); font-size: 15px; }
  .termstrip { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 12px; }
  .termstrip .cell { padding: 8px 10px; border: 1px solid var(--line); border-radius: 8px; background: #fff; }
  .termstrip small { display: block; font-size: 11.5px; color: var(--ink3); letter-spacing: .04em; }
  .termstrip b { display: block; margin-top: 2px; font-family: var(--serif); font-size: 17px; color: var(--brand-deep); }
  .scalebar { margin-top: 10px; height: 10px; border-radius: 999px; background: #efe4cd; overflow: hidden; }
  .scalebar i { display: block; height: 100%; width: 0; background: linear-gradient(90deg, var(--ochre), var(--brand)); transition: width .18s ease; }
  .sec-sub, .groupline, .chartnote, .quiz__bar { color: var(--ink2); }
  .termstrip small, .legend-row { color: var(--ink2); }
  @media (max-width: 760px) {
    .termstrip { grid-template-columns: repeat(2, 1fr); }
    .dtable { font-size: 12px; }
    .dtable th, .dtable td { padding: 5px 4px; }
    .statstage { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .statstage svg { min-width: 520px; }
  }
"""
CSS = CSS + CH9_CSS + CH10_CSS + CH11_CSS + CH12_CSS

COMMON_JS = r"""
(function () {
  "use strict";
  var C6 = window.C6 = {};
  function fmt(v) {
    if (Math.abs(v - Math.round(v)) < 1e-9) return String(Math.round(v)).replace("-", "−");
    return String(Math.round(v * 10) / 10).replace("-", "−");
  }
  C6.fmt = fmt;
  C6.clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
  C6.$ = function (id) { return document.getElementById(id); };
  C6.polar = function (cx, cy, r, deg) {
    var rad = deg * Math.PI / 180;
    return [cx + r * Math.cos(rad), cy - r * Math.sin(rad)];
  };
  C6.ns = "http://www.w3.org/2000/svg";
  C6.svg = function (tag, attrs, parent) {
    var n = document.createElementNS(C6.ns, tag);
    for (var k in attrs) if (attrs.hasOwnProperty(k)) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  };
  /* 屏幕坐标 → viewBox 坐标：按 SVG 自己的 CTM 反算，
     兼容 max-height 造成的留白与等比缩放。 */
  C6.pt = function (svg, ev) {
    var p = svg.createSVGPoint();
    p.x = ev.clientX;
    p.y = ev.clientY;
    var m = svg.getScreenCTM();
    if (!m) return { x: 0, y: 0 };
    var q = p.matrixTransform(m.inverse());
    return { x: q.x, y: q.y };
  };

  function setFb(box, ok, msg) {
    box.classList.add("is-open");
    box.innerHTML = (ok ? "<b>对。</b>" : "<b>再想想。</b>") + msg;
  }
  C6.setFb = setFb;

  /* 即时判断（二选一 / 多选一） */
  document.querySelectorAll("[data-pick]").forEach(function (group) {
    var fb = group.querySelector(".pick__fb");
    var btns = group.querySelectorAll("button[data-ok]");
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        if (group.dataset.done) return;
        group.dataset.done = "1";
        var ok = b.getAttribute("data-ok") === "1";
        btns.forEach(function (x) {
          x.classList.add("is-locked");
          if (x.getAttribute("data-ok") === "1") x.classList.add("is-ok");
        });
        if (!ok) b.classList.add("is-bad");
        if (fb) setFb(fb, ok, fb.getAttribute("data-fb") || "");
      });
    });
  });

  /* L1 依据填空 */
  document.querySelectorAll("select.blank").forEach(function (sel) {
    sel.addEventListener("change", function () {
      if (!sel.value) return;
      var ok = sel.value === sel.getAttribute("data-ans");
      sel.classList.remove("is-ok", "is-bad");
      sel.classList.add(ok ? "is-ok" : "is-bad");
    });
  });

  /* 分层选项卡（只处理直接子级，支持嵌套） */
  document.querySelectorAll("[data-ladder]").forEach(function (box) {
    var tabs = box.querySelectorAll(":scope > .ladder__tabs > .ladder__tab");
    var panels = box.querySelectorAll(":scope > .ladder__panel");
    tabs.forEach(function (t) {
      t.addEventListener("click", function () {
        var key = t.getAttribute("data-ltab");
        tabs.forEach(function (x) { x.classList.toggle("is-on", x === t); });
        panels.forEach(function (p) {
          p.classList.toggle("is-on", p.getAttribute("data-lpanel") === key);
        });
      });
    });
  });

  /* 按钮组切换（非判分） */
  document.querySelectorAll("[data-toggle-group]").forEach(function (box) {
    var btns = box.querySelectorAll("button[data-tg]");
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        btns.forEach(function (x) { x.classList.toggle("is-on", x === b); });
        var ev = new CustomEvent("c6:toggle", { detail: { key: b.getAttribute("data-tg") } });
        box.dispatchEvent(ev);
      });
    });
  });

  /* L3 自检：按关键词提示缺哪一项，不判分 */
  document.querySelectorAll("[data-selfcheck]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var ta = document.getElementById(btn.getAttribute("data-selfcheck"));
      var ref = document.getElementById(btn.getAttribute("data-ref"));
      var list = document.getElementById(btn.getAttribute("data-list"));
      var text = (ta && ta.value ? ta.value : "").replace(/\s/g, "");
      var keys = (btn.getAttribute("data-keys") || "").split("|");
      var labels = (btn.getAttribute("data-labels") || "").split("|");
      if (list) {
        list.innerHTML = "";
        keys.forEach(function (k, i) {
          var li = document.createElement("li");
          var hit = text.indexOf(k) >= 0;
          li.className = hit ? "is-ok" : "is-miss";
          li.textContent = (hit ? "有：" : "缺：") + labels[i];
          list.appendChild(li);
        });
      }
      if (ref) ref.classList.add("is-open");
    });
  });

  /* 检测 */
  var qs = document.querySelectorAll("#quizSec .q");
  var quizStat = document.getElementById("quizStat");
  var quizReset = document.getElementById("quizReset");
  var answered = 0, correct = 0;
  function updateStat() {
    if (quizStat) quizStat.textContent = "已答 " + answered + " / " + qs.length + " · 答对 " + correct;
  }
  qs.forEach(function (q) {
    var opts = q.querySelectorAll(".q__opts button");
    opts.forEach(function (b) {
      b.addEventListener("click", function () {
        if (q.dataset.done) return;
        q.dataset.done = "1";
        var ok = b.getAttribute("data-ok") === "1";
        opts.forEach(function (x) {
          x.classList.add("is-locked");
          if (x.getAttribute("data-ok") === "1") x.classList.add("is-ok");
        });
        if (!ok) b.classList.add("is-bad");
        q.querySelector(".q__fb").classList.add("is-open");
        answered += 1;
        if (ok) correct += 1;
        updateStat();
      });
    });
  });
  if (quizReset) quizReset.addEventListener("click", function () {
    answered = 0; correct = 0;
    qs.forEach(function (q) {
      delete q.dataset.done;
      q.querySelectorAll(".q__opts button").forEach(function (b) {
        b.classList.remove("is-ok", "is-bad", "is-locked");
      });
      q.querySelector(".q__fb").classList.remove("is-open");
    });
    updateStat();
  });
  updateStat();

  /* 教师模式 */
  var teacher = document.getElementById("teacherPanel");
  var teacherBtn = document.getElementById("teacherBtn");
  function setTeacher(open) {
    if (!teacher) return;
    teacher.classList.toggle("is-open", open);
    teacher.setAttribute("aria-hidden", open ? "false" : "true");
    if (teacherBtn) teacherBtn.setAttribute("aria-expanded", open ? "true" : "false");
  }
  if (teacherBtn) teacherBtn.addEventListener("click", function () {
    setTeacher(!teacher.classList.contains("is-open"));
  });
  var tc = document.getElementById("teacherClose");
  if (tc) tc.addEventListener("click", function () { setTeacher(false); });

  document.querySelectorAll("[data-preset]").forEach(function (b) {
    b.addEventListener("click", function () {
      var target = document.getElementById(b.getAttribute("data-target"));
      var note = document.getElementById("presetNote");
      if (note) note.textContent = b.getAttribute("data-note") || "";
      if (target) target.scrollIntoView({ block: "start" });
    });
  });

  /* 投影与全屏 */
  var projectorBtn = document.getElementById("projectorBtn");
  if (projectorBtn) projectorBtn.addEventListener("click", function () {
    var on = !document.body.classList.contains("is-projector");
    document.body.classList.toggle("is-projector", on);
    projectorBtn.setAttribute("aria-pressed", on ? "true" : "false");
  });
  var fullBtn = document.getElementById("fullBtn");
  if (fullBtn) {
    fullBtn.addEventListener("click", function () {
      if (!document.fullscreenElement) {
        if (document.documentElement.requestFullscreen) document.documentElement.requestFullscreen();
      } else if (document.exitFullscreen) {
        document.exitFullscreen();
      }
    });
    document.addEventListener("fullscreenchange", function () {
      fullBtn.textContent = document.fullscreenElement ? "退出全屏" : "全屏";
    });
  }

  document.addEventListener("keydown", function (e) {
    var tag = (e.target.tagName || "").toLowerCase();
    var typing = tag === "input" || tag === "textarea" || tag === "select" || e.target.isContentEditable;
    if (typing) return;
    if (e.key === "t" || e.key === "T") {
      e.preventDefault();
      setTeacher(!teacher.classList.contains("is-open"));
    } else if (e.key === "Escape") {
      setTeacher(false);
    }
  });
})();
"""

TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}} · {{CHAPTER_LABEL}}</title>
<script>
  if (/[?&]embed=1/.test(location.search)) document.documentElement.className += " embed";
</script>
<style>{{CSS}}{{EXTRA_CSS}}</style>
</head>
<body>

<header class="bar">
  <a class="bar__back" href="../../../index.html#s={{ID}}" target="_top">← 返回 {{ID}}</a>
  <span class="bar__crumb">{{CHAPTER_CRUMB}} · {{ID}}</span>
  <div class="bar__tools">
    <button class="tool-btn" id="projectorBtn" type="button" aria-pressed="false">投影模式</button>
    <button class="tool-btn" id="fullBtn" type="button">全屏</button>
    <button class="tool-btn" id="teacherBtn" type="button" aria-expanded="false">教师模式 T</button>
  </div>
</header>

<main>
  <header class="hero">
    <p class="eyebrow">{{CHAPTER_EYEBROW}}</p>
    <h1>{{TITLE}}<small>{{SUBTITLE}}</small></h1>
    <div class="badges">{{BADGES}}</div>
    <p class="goal">{{GOAL}}</p>
  </header>
{{SECTIONS}}
</main>

<footer>
  <div class="foot-line">
    <span>教材：2024 人教版{{BOOK_LABEL}} · {{CHAPTER_LABEL}} {{ID}} {{TITLE}}</span>
    <span>核对日期：2026-12-02（电子课本 p.{{PAGE}}）</span>
    <span>模型版本：1（按 2024 版正文与例题制作）</span>
    <span>无数据收集 · 断网可用</span>
  </div>
  <p class="is-hidden" id="presetNote"></p>
</footer>

<aside class="teacher" id="teacherPanel" aria-label="教师模式" aria-hidden="true">
  <button class="tool-btn" type="button" id="teacherClose">关闭</button>
{{TEACHER}}
</aside>

<script>
{{COMMON_JS}}
{{SCRIPT}}
</script>
</body>
</html>
"""


def render(page):
    html = TEMPLATE
    html = html.replace("{{CSS}}", CSS)
    html = html.replace("{{EXTRA_CSS}}", page.get("extra_css", ""))
    html = html.replace("{{TITLE}}", page["title"])
    html = html.replace("{{SUBTITLE}}", page["subtitle"])
    html = html.replace("{{BADGES}}", page["badges"])
    html = html.replace("{{GOAL}}", page["goal"])
    html = html.replace("{{SECTIONS}}", page["sections"])
    html = html.replace("{{TEACHER}}", page["teacher"])
    html = html.replace("{{COMMON_JS}}", COMMON_JS)
    html = html.replace("{{SCRIPT}}", page["script"])
    html = html.replace("{{ID}}", page["id"])
    html = html.replace("{{PAGE}}", page.get("page", ""))
    html = html.replace("{{CHAPTER_LABEL}}", page.get("chapter_label", "第 16 章 整式的乘法"))
    html = html.replace("{{CHAPTER_CRUMB}}", page.get("chapter_crumb", "八上 · 第 16 章 整式的乘法"))
    html = html.replace("{{CHAPTER_EYEBROW}}", page.get("chapter_eyebrow", "整式的乘法 · 2024 人教版 · 八上第 16 章"))
    html = html.replace("{{BOOK_LABEL}}", page.get("book_label", "八年级上册"))
    return html


def badges(items):
    out = []
    for i, t in enumerate(items):
        cls = "badge badge--brand" if i == 0 else "badge"
        out.append('<span class="%s">%s</span>' % (cls, t))
    return "\n      ".join(out)


def quiz_block(items):
    out = []
    for i, it in enumerate(items, 1):
        opts = []
        for text, ok in it["opts"]:
            opts.append('          <button type="button" data-ok="%d">%s</button>' % (1 if ok else 0, text))
        out.append(
            '      <div class="q">\n'
            '        <p class="q__stem">%d. %s</p>\n'
            '        <div class="q__opts">\n%s\n        </div>\n'
            '        <div class="q__fb"><b>解析：</b>%s</div>\n'
            '      </div>' % (i, it["stem"], "\n".join(opts), it["fb"])
        )
    return '<div class="quiz" id="quiz">\n' + "\n".join(out) + '\n    </div>'


def mis_block(items):
    out = []
    for i, (title, body) in enumerate(items, 1):
        out.append(
            '      <div class="mis"><div class="mis__wrong">错误 %02d</div>'
            '<h3>%s</h3><p>%s</p></div>' % (i, title, body)
        )
    return '<div class="mis-grid">\n' + "\n".join(out) + '\n    </div>'
