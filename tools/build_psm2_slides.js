const PptxGenJS = require("pptxgenjs");
const p = new PptxGenJS();
p.defineLayout({ name: "W", width: 13.33, height: 7.5 });
p.layout = "W";

const TEAL = "0F766E", INK = "14201E", DIM = "5B6B68", SOFT = "D3EBE7",
      GOOD = "15803D", BAD = "B91C1C", WHITE = "FFFFFF", BG = "F5F8F7";
const IMG = "C:\\Users\\Admin\\Documents\\RapidTruth\\diagrams\\fig_usage_flow.png";

let SLIDE_NO = 1;
function base(title) {
  const s = p.addSlide();
  s.background = { color: WHITE };
  // left accent stripe (full height)
  s.addShape(p.ShapeType.rect, { x: 0, y: 0, w: 0.28, h: 7.5, fill: { color: TEAL } });
  s.addText(title, { x: 0.6, y: 0.3, w: 12.3, h: 0.95, fontFace: "Calibri",
    fontSize: 36, bold: true, color: INK });
  s.addShape(p.ShapeType.rect, { x: 0.62, y: 1.28, w: 3.0, h: 0.09, fill: { color: TEAL } });
  // slide number
  s.addText(String(++SLIDE_NO), { x: 12.7, y: 6.95, w: 0.5, h: 0.4, fontFace: "Calibri",
    fontSize: 13, color: DIM, align: "right" });
  return s;
}
function bullets(s, items, opts = {}) {
  s.addText(items.map(t => ({ text: t, options: { bullet: { code: "2022" }, breakLine: true } })),
    { x: opts.x || 0.75, y: opts.y || 1.7, w: opts.w || 12, h: opts.h || 5.2,
      fontFace: "Calibri", fontSize: opts.fs || 24, color: INK, lineSpacingMultiple: 1.3, valign: "top" });
}

// ---------- 1. Title ----------
let s = p.addSlide();
s.background = { color: INK };
s.addShape(p.ShapeType.rect, { x: 0, y: 3.0, w: 13.33, h: 0.06, fill: { color: TEAL } });
s.addText("RapidTruth", { x: 0.8, y: 1.4, w: 11.7, h: 1.2, fontFace: "Calibri", fontSize: 66, bold: true, color: WHITE });
s.addText("A Bilingual WhatsApp Health-Misinformation Fact-Checker for Malaysia",
  { x: 0.8, y: 3.15, w: 11.7, h: 1.0, fontFace: "Calibri", fontSize: 26, color: "9FD8D0" });
s.addText([
  { text: "Hazmie Lutfy Bin Sazalee\n", options: { fontSize: 20, color: WHITE, bold: true } },
  { text: "Supervisor: Ts. Dr. Sazalinsyah Bin Razali\n", options: { fontSize: 17, color: "9FD8D0" } },
  { text: "Evaluator: Dr. Nurul Hamizah Binti Mohamed\n", options: { fontSize: 17, color: "9FD8D0" } },
  { text: "Dept. of Intelligent Computing · Faculty of AI and Cyber Security, UTeM\n", options: { fontSize: 15, color: "9FD8D0" } },
  { text: "Projek Sarjana Muda 2 (PSM 2)", options: { fontSize: 15, color: "9FD8D0" } },
], { x: 0.8, y: 4.6, w: 11.7, h: 2.0, fontFace: "Calibri", lineSpacingMultiple: 1.15 });

// ---------- 2. Problem ----------
s = base("Problem & Motivation");
bullets(s, [
  "Health misinformation spreads rapidly on WhatsApp in Malaysia — often in Malay.",
  "Miracle cures, anti-vaccine rumours, and viral hoaxes reach millions.",
  "Existing detection models are trained on English, foreign data (e.g. COVID datasets).",
  "They generalise poorly to Malaysian, Malay-language claims.",
  "Result: the people most exposed to local health misinformation are least protected.",
]);

// ---------- 3. Objectives ----------
s = base("Objectives");
s.addText([
  { text: "1.  To develop a WhatsApp-based bilingual (Malay + English) health-misinformation fact-checker that classifies messages as REAL / FAKE / UNCERTAIN with a Truth Score.\n\n", options: {} },
  { text: "2.  To improve detection of Malaysian health misinformation by supplementing a global dataset with locally-sourced Malaysian data.\n\n", options: {} },
  { text: "3.  To evaluate the system's classification performance and usability through model testing and a user study.", options: {} },
], { x: 0.8, y: 1.8, w: 11.9, h: 4.8, fontFace: "Calibri", fontSize: 26, color: INK, lineSpacingMultiple: 1.15, valign: "top" });

// ---------- 4. Hypothesis ----------
s = base("Research Question");
s.addShape(p.ShapeType.roundRect, { x: 0.9, y: 2.1, w: 11.5, h: 2.3, rectRadius: 0.1,
  fill: { color: SOFT }, line: { color: TEAL, width: 1.5 } });
s.addText([
  { text: "Hypothesis\n", options: { bold: true, color: TEAL, fontSize: 24 } },
  { text: "Supplementing a global dataset with locally-sourced Malaysian data will substantially improve detection of Malaysian health misinformation.",
    options: { color: INK, fontSize: 27 } },
], { x: 1.3, y: 2.3, w: 10.7, h: 1.9, fontFace: "Calibri", valign: "middle", lineSpacingMultiple: 1.1 });
s.addText("Tested with a controlled three-model experiment (global vs local vs combined).",
  { x: 0.9, y: 4.8, w: 11.5, h: 0.6, fontFace: "Calibri", fontSize: 20, color: DIM, italic: true });

// ---------- 4b. Related Work ----------
s = base("Related Work");
bullets(s, [
  "Government portals (e.g. Sebenarnya.my) fact-check manually on the web — not on WhatsApp, where hoaxes actually spread.",
  "Prior detection models are trained mostly on English, foreign datasets (e.g. CoAID) — weak on Malay claims.",
  "No existing bilingual, WhatsApp-native, ML fact-checker for the Malaysian health context.",
  "Techniques used: multilingual NLP (BERT) to classify, OCR to read images, web scraping to read links / PDFs.",
], { fs: 21 });
s.addText("Gap addressed: a bilingual, WhatsApp-native, machine-learning fact-checker trained on local Malaysian data.",
  { x: 0.7, y: 6.05, w: 12, h: 0.7, fontFace: "Calibri", fontSize: 16, color: DIM, italic: true, align: "center" });

// ---------- 5. How it works ----------
s = base("How It Works");
s.addImage({ path: IMG, x: 5.35, y: 1.45, w: 4.6, h: 3.46 });
s.addText("Figure 4.4 — Message-handling flow (see report §4.6)",
  { x: 5.35, y: 4.95, w: 4.6, h: 0.35, fontFace: "Calibri", fontSize: 13, color: DIM, italic: true, align: "center" });
bullets(s, [
  "User forwards a health message",
  "Parse & clean (OCR / PDF / URL)",
  "BERT classifier → Truth Score",
  "Retrieve evidence (RAG)",
  "Reply with verdict + evidence",
], { x: 0.75, y: 1.85, w: 4.4, h: 4.2, fs: 22 });
s.addText("Fine-tuned multilingual BERT · PostgreSQL evidence base · FAISS virality check · FastAPI + WhatsApp Cloud API",
  { x: 0.7, y: 6.0, w: 12, h: 0.8, fontFace: "Calibri", fontSize: 16, color: DIM, align: "center" });

// ---------- 5b. Multimodal input ----------
s = base("Handles Four Input Types");
s.addTable([
  [{ text: "Input", options: { bold: true, color: WHITE, fill: TEAL } },
   { text: "How it's processed", options: { bold: true, color: WHITE, fill: TEAL } },
   { text: "Technology", options: { bold: true, color: WHITE, fill: TEAL } }],
  ["Text", "Used directly as the claim", "—"],
  ["Image", "Text extracted via OCR", "Tesseract OCR"],
  ["PDF", "Text extracted from the document", "PyMuPDF"],
  ["Link (URL)", "Article fetched & main text extracted", "trafilatura"],
], { x: 0.9, y: 1.85, w: 11.5, colW: [2.7, 5.9, 2.9], fontFace: "Calibri", fontSize: 21, color: INK, border: { pt: 0.5, color: "CCCCCC" }, valign: "middle", rowH: 0.82 });
s.addText("All four are converted to clean text, then classified by the same pipeline.",
  { x: 0.9, y: 6.45, w: 11.5, h: 0.6, fontFace: "Calibri", fontSize: 19, color: DIM, italic: true, align: "center" });

// ---------- 6. Dataset ----------
s = base("Dataset — 937 Claims");
s.addTable([
  [{ text: "Source", options: { bold: true, color: WHITE, fill: TEAL } },
   { text: "Language", options: { bold: true, color: WHITE, fill: TEAL } },
   { text: "Fake", options: { bold: true, color: WHITE, fill: TEAL } },
   { text: "Real", options: { bold: true, color: WHITE, fill: TEAL } },
   { text: "Total", options: { bold: true, color: WHITE, fill: TEAL } }],
  ["CoAID (global)", "English", "200", "200", "400"],
  ["Sebenarnya.my (local)", "Malay", "250", "0", "250"],
  ["Curated (verified)", "Malay + English", "110", "177", "287"],
  [{ text: "Total", options: { bold: true } }, { text: "460 MY · 393 EN · 84 mix", options: { bold: true } },
   { text: "560", options: { bold: true } }, { text: "377", options: { bold: true } },
   { text: "937", options: { bold: true } }],
], { x: 0.7, y: 1.75, w: 12, colW: [3.2, 3.6, 1.7, 1.7, 1.8], fontFace: "Calibri", fontSize: 20, color: INK, border: { pt: 0.5, color: "CCCCCC" }, align: "left", valign: "middle", rowH: 0.8 });
s.addText("Labels tally: 560 fake + 377 real = 937.  Languages tally: 460 Malay + 393 English + 84 mixed = 937.  Curated true claims verified against WHO / KKM / CDC.",
  { x: 0.7, y: 6.05, w: 12, h: 0.7, fontFace: "Calibri", fontSize: 15, color: DIM, italic: true });

// ---------- 7. Experiment ----------
s = base("Three-Model Experiment");
bullets(s, [
  "M1 — trained on CoAID only (global baseline)",
  "M2 — trained on local data only (Sebenarnya + curated)",
  "M3 — trained on the combined dataset (CoAID + Sebenarnya + curated)",
  "Same architecture & hyperparameters — only the training data differs.",
  "Split: one shared 85 / 15 stratified hold-out — 796 train, 141 test. No leakage; class-weighted loss for imbalance.",
], { fs: 22 });
s.addText("Fine-tuning = continue-training pre-trained multilingual BERT with a classification head on our labelled claims.  Config: 3 epochs · lr 2e-5 · batch 8 · max length 256 · AdamW.",
  { x: 0.7, y: 5.95, w: 12, h: 0.8, fontFace: "Calibri", fontSize: 15, color: DIM, italic: true, align: "center" });

// ---------- 8. Results ----------
s = base("Results — Combined Model Wins (Macro-F1 0.927)");
s.addTable([
  [{ text: "Model", options: { bold: true, color: WHITE, fill: TEAL } },
   { text: "Accuracy", options: { bold: true, color: WHITE, fill: TEAL } },
   { text: "Macro-F1", options: { bold: true, color: WHITE, fill: TEAL } },
   { text: "Bal. Acc.", options: { bold: true, color: WHITE, fill: TEAL } },
   { text: "Malay Acc.", options: { bold: true, color: WHITE, fill: TEAL } }],
  ["M1 — CoAID only", "53.9%", "0.533", "0.537", { text: "17.7%", options: { color: BAD, bold: true } }],
  ["M2 — Local only", "68.8%", "0.649", "0.648", "96.8%"],
  [{ text: "M3 — Combined", options: { bold: true, fill: SOFT } },
   { text: "92.9%", options: { bold: true, fill: SOFT } },
   { text: "0.927", options: { bold: true, fill: SOFT } },
   { text: "0.932", options: { bold: true, fill: SOFT } },
   { text: "95.2%", options: { bold: true, fill: SOFT, color: GOOD } }],
], { x: 0.9, y: 1.85, w: 11.5, colW: [3.5, 2.0, 2.0, 2.0, 2.0], fontFace: "Calibri", fontSize: 22, color: INK, border: { pt: 0.5, color: "CCCCCC" }, valign: "middle", rowH: 0.95 });
s.addText([
  { text: "Macro-F1 = mean of per-class F1; Balanced Acc. = mean of per-class recall — both robust to imbalance (M1's 0.537 ≈ random). ", options: { bold: true } },
  { text: "Combined model wins on every metric and reaches 95% on Malay claims.", options: {} },
], { x: 0.9, y: 5.55, w: 11.5, h: 1.1, fontFace: "Calibri", fontSize: 18, color: INK, align: "center", lineSpacingMultiple: 1.1 });

// ---------- 9. Confusion matrix ----------
s = base("Best Model — Confusion Matrix");
s.addTable([
  ["", { text: "Predicted FAKE", options: { bold: true, fill: TEAL, color: WHITE } },
       { text: "Predicted REAL", options: { bold: true, fill: TEAL, color: WHITE } }],
  [{ text: "Actual FAKE", options: { bold: true, fill: TEAL, color: WHITE } },
   { text: "TP = 77", options: { fill: "DCF3E3" } }, { text: "FN = 7", options: { fill: "FBE0E0" } }],
  [{ text: "Actual REAL", options: { bold: true, fill: TEAL, color: WHITE } },
   { text: "FP = 3", options: { fill: "FBEDD4" } }, { text: "TN = 54", options: { fill: "DCF3E3" } }],
], { x: 2.35, y: 1.9, w: 8.6, fontFace: "Calibri", fontSize: 26, bold: true, color: INK, border: { pt: 1, color: "FFFFFF" }, align: "center", valign: "middle", rowH: 1.15 });
s.addText("FAKE precision 0.96 · recall 0.92 — catches hoaxes, rarely flags real claims.",
  { x: 0.9, y: 5.6, w: 11.5, h: 0.6, fontFace: "Calibri", fontSize: 20, color: INK, align: "center" });

// ---------- 10. Deployment ----------
s = base("Deployment");
bullets(s, [
  "PSM 1: self-hosted gateway (Evolution API) blocked by WhatsApp's LID privacy masking.",
  "PSM 2: migrated to the official WhatsApp Business Cloud API — LID limitation removed.",
  "Webhook + permanent token configured; verified end-to-end with a live message.",
  "Running now on a Meta test number (live demo-ready).",
  "Final step for full public launch: register a dedicated number (pending telco verification).",
]);

// ---------- 11. Testing ----------
s = base("Testing & Evaluation");
bullets(s, [
  "Model evaluation: 0.927 macro-F1 (imbalance-robust), 92.9% accuracy on a 141-claim held-out test set.",
  "Functional testing: 8 test cases (Malay + English, fake + real) — all passed.",
  "Live end-to-end test on the deployed bot confirmed the full pipeline.",
  "User study (in progress): 10 participants, M1 vs M3, testing all 4 input types + questionnaire.",
], { fs: 22, h: 3.6 });
s.addText("8 / 8 functional tests PASSED", { x: 2.0, y: 5.7, w: 9.3, h: 0.9, fontFace: "Calibri",
  fontSize: 30, bold: true, color: GOOD, align: "center" });

// ---------- 12. Limitations & Future Work ----------
s = base("Limitations & Future Work");
bullets(s, [
  "Evidence base (107 facts) is modest — expanding it improves coverage.",
  "Model can be sensitive to very noisy / branded input; robustness testing planned.",
  "Register the dedicated public number (pending telco verification).",
  "Support for more Malaysian languages (Mandarin, Tamil).",
  "Multi-seed evaluation for statistical rigour.",
]);

// ---------- 13. Conclusion ----------
s = base("Conclusion");
bullets(s, [
  "Built a working bilingual WhatsApp health fact-checker.",
  "Proved that locally-sourced Malaysian data lifts accuracy from 54% to 93% (18% → 95% on Malay).",
  "Integrated + verified on the official WhatsApp Business Cloud API (public number = final step).",
  "Complete: system, dataset, experiment, report, and IEEE technical paper.",
], { fs: 24 });

// ---------- 14. Thank you ----------
s = p.addSlide();
s.background = { color: INK };
s.addText("Thank You", { x: 0.8, y: 2.4, w: 11.7, h: 1.4, fontFace: "Calibri", fontSize: 64, bold: true, color: WHITE });
s.addText("RapidTruth — Tidak Pasti, Jangan Kongsi", { x: 0.8, y: 4.0, w: 11.7, h: 0.8, fontFace: "Calibri", fontSize: 26, color: "9FD8D0" });
s.addText("Demo available on WhatsApp", { x: 0.8, y: 4.95, w: 11.7, h: 0.6, fontFace: "Calibri", fontSize: 20, color: "9FD8D0" });

p.writeFile({ fileName: "C:\\Users\\Admin\\Documents\\RapidTruth\\RapidTruth_PSM2_Slides.pptx" })
  .then(f => console.log("Saved:", f));
