const pptxgen = require("pptxgenjs");
const p = new pptxgen();
p.layout = "LAYOUT_16x9";          // 10 x 5.625 in
p.author = "Hazmie Lutfy Bin Sazalee";
p.title = "RapidTruth PSM";

// ---- palette ----
const DARK = "0B3C49", TEAL = "028090", MINT = "02C39A";
const INK = "1E293B", MUTE = "64748B", CARD = "EEF5F6", WHITE = "FFFFFF";
const RED = "C0392B", AMBER = "B9770E", GREEN = "2E9E5B";
const DIAG = "C:/Users/Admin/Documents/RapidTruth/diagrams";
const HFONT = "Trebuchet MS", BFONT = "Calibri";
const sh = () => ({ type: "outer", color: "000000", blur: 7, offset: 3, angle: 135, opacity: 0.16 });

function header(s, title, kicker) {
  if (kicker) s.addText(kicker.toUpperCase(), { x: 0.6, y: 0.35, w: 9, h: 0.3, fontFace: HFONT, fontSize: 12, color: TEAL, bold: true, charSpacing: 2, margin: 0 });
  s.addText(title, { x: 0.6, y: 0.62, w: 8.8, h: 0.75, fontFace: HFONT, fontSize: 30, color: INK, bold: true, margin: 0 });
}
function card(s, x, y, w, h, fill) {
  s.addShape(p.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill || CARD }, line: { color: "DCE7E9", width: 1 }, rectRadius: 0.08, shadow: sh() });
}
function numCircle(s, x, y, n, color) {
  s.addShape(p.shapes.OVAL, { x, y, w: 0.5, h: 0.5, fill: { color: color || TEAL } });
  s.addText(String(n), { x, y, w: 0.5, h: 0.5, align: "center", valign: "middle", fontFace: HFONT, fontSize: 18, bold: true, color: WHITE, margin: 0 });
}

// ===== 1. TITLE =====
let s = p.addSlide(); s.background = { color: DARK };
s.addShape(p.shapes.OVAL, { x: 8.4, y: -1.1, w: 3.2, h: 3.2, fill: { color: TEAL, transparency: 60 } });
s.addShape(p.shapes.OVAL, { x: -0.9, y: 3.6, w: 2.8, h: 2.8, fill: { color: MINT, transparency: 70 } });
s.addText("RapidTruth", { x: 0.7, y: 1.5, w: 9, h: 0.9, fontFace: HFONT, fontSize: 54, bold: true, color: WHITE, margin: 0 });
s.addText("An AI-Powered WhatsApp Fact-Checker for Health Misinformation in Malaysia",
  { x: 0.72, y: 2.45, w: 8.6, h: 0.8, fontFace: BFONT, fontSize: 18, color: "CADCFC", margin: 0 });
s.addText([
  { text: "Hazmie Lutfy Bin Sazalee", options: { bold: true, color: WHITE, breakLine: true } },
  { text: "Supervisor: Dr. Sazalinsyah Bin Razali", options: { color: "CADCFC", breakLine: true } },
  { text: "Faculty of Artificial Intelligence and Cyber Security, UTeM", options: { color: "CADCFC" } },
], { x: 0.72, y: 4.0, w: 9, h: 1.1, fontFace: BFONT, fontSize: 14, margin: 0 });

// ===== 2. PROBLEM BACKGROUND =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "The Problem", "Background");
const probs = [
  ["Viral & fast", "Health hoaxes spread on WhatsApp faster than manual fact-checkers can respond."],
  ["Bilingual nuance", "Global detectors miss Malay and mixed 'Bahasa Rojak' health claims."],
  ["Friction to verify", "Existing tools need users to leave the app and search a website."],
];
probs.forEach((c, i) => {
  const y = 1.7 + i * 1.18;
  card(s, 0.6, y, 8.8, 1.02);
  numCircle(s, 0.85, y + 0.26, i + 1);
  s.addText(c[0], { x: 1.55, y: y + 0.14, w: 7.6, h: 0.35, fontFace: HFONT, fontSize: 16, bold: true, color: TEAL, margin: 0 });
  s.addText(c[1], { x: 1.55, y: y + 0.5, w: 7.6, h: 0.45, fontFace: BFONT, fontSize: 13, color: INK, margin: 0 });
});

// ===== 3. OBJECTIVES =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "Project Objectives", "Aims");
const objs = [
  "Design a multilingual BERT NLP pipeline for bilingual (English + Malay) health claim classification, producing a Truth Score and verdict.",
  "Implement a WhatsApp chatbot interface via the Evolution API so users verify claims without leaving the app.",
  "Integrate a verified medical knowledge base (RAG) and multimodal inputs (text, image, PDF, URL).",
  "Evaluate the system's ability to distinguish deceptive health claims from authentic reports.",
];
objs.forEach((t, i) => {
  const y = 1.65 + i * 0.92;
  numCircle(s, 0.7, y, i + 1, i % 2 ? MINT : TEAL);
  s.addText(t, { x: 1.4, y: y - 0.05, w: 8, h: 0.8, fontFace: BFONT, fontSize: 14.5, color: INK, valign: "middle", margin: 0 });
});

// ===== 4. EXISTING SYSTEMS =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "Existing Systems vs RapidTruth", "Literature Review");
const hd = (t) => ({ text: t, options: { fill: { color: TEAL }, color: WHITE, bold: true, fontSize: 11, align: "center", valign: "middle" } });
const rt = (t, c) => ({ text: t, options: { color: c || INK, fontSize: 11, align: "center", valign: "middle" } });
const lc = (t) => ({ text: t, options: { color: INK, bold: true, fontSize: 11, align: "left", valign: "middle" } });
const rows = [
  [hd("Capability"), hd("Sebenarnya"), hd("AIFA"), hd("BeritaDebunked"), hd("MyCheck"), hd("RapidTruth")],
  [lc("WhatsApp-native"), rt("No", RED), rt("Yes", GREEN), rt("No", RED), rt("No", RED), rt("Yes", GREEN)],
  [lc("Health-domain focus"), rt("No", RED), rt("No", RED), rt("No", RED), rt("No", RED), rt("Yes", GREEN)],
  [lc("Bilingual NLP"), rt("Partial", AMBER), rt("Partial", AMBER), rt("No", RED), rt("No", RED), rt("Yes", GREEN)],
  [lc("Truth Score"), rt("No", RED), rt("No", RED), rt("No", RED), rt("No", RED), rt("Yes", GREEN)],
  [lc("Virality tracking"), rt("No", RED), rt("No", RED), rt("No", RED), rt("No", RED), rt("Yes", GREEN)],
  [lc("Automated 24/7"), rt("Manual", AMBER), rt("Partial", AMBER), rt("Partial", AMBER), rt("Manual", AMBER), rt("Yes", GREEN)],
];
s.addTable(rows, { x: 0.6, y: 1.6, w: 8.8, colW: [2.4, 1.2, 1.0, 1.7, 1.1, 1.4], rowH: 0.46, border: { pt: 0.5, color: "D5E1E3" }, fill: { color: WHITE }, valign: "middle" });

// ===== 5. METHODOLOGY =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "Methodology", "Agile Development");
s.addText([
  { text: "Agile, iterative development across PSM 1 and PSM 2.", options: { breakLine: true, bold: true, color: INK } },
  { text: "Planning, Requirement Analysis, Design, then 4 implementation sprints, Testing & Evaluation.", options: { color: MUTE } },
], { x: 0.6, y: 1.6, w: 4.2, h: 1.4, fontFace: BFONT, fontSize: 14, margin: 0 });
s.addImage({ path: `${DIAG}/fig_methodology.png`, x: 4.9, y: 1.35, w: 4.6, h: 3.9, sizing: { type: "contain", w: 4.6, h: 3.9 } });

// ===== 6. ARCHITECTURE =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "System Architecture", "Design");
s.addImage({ path: `${DIAG}/fig_rapidtruth_arch.png`, x: 1.4, y: 1.45, w: 7.2, h: 3.8, sizing: { type: "contain", w: 7.2, h: 3.8 } });

// ===== 7. PROCESS FLOW =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "How It Works", "Process Flow");
s.addImage({ path: `${DIAG}/fig_rapidtruth_flow.png`, x: 3.0, y: 1.3, w: 4.0, h: 4.1, sizing: { type: "contain", w: 4.0, h: 4.1 } });
const flowNotes = [["Receive", "text / image / PDF / URL"], ["Classify", "BERT Truth Score"], ["Retrieve", "RAG evidence"], ["Alert", "FAISS virality"]];
flowNotes.forEach((c, i) => {
  const y = 1.5 + i * 0.95;
  s.addText(c[0], { x: 0.5, y, w: 2.2, h: 0.3, fontFace: HFONT, fontSize: 15, bold: true, color: TEAL, margin: 0 });
  s.addText(c[1], { x: 0.5, y: y + 0.32, w: 2.3, h: 0.4, fontFace: BFONT, fontSize: 11.5, color: MUTE, margin: 0 });
});

// ===== 8. AI COMPONENTS =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "The AI Core", "Intelligence");
const ai = [
  ["BERT Classifier", "Fine-tuned multilingual BERT outputs a Truth Score and verdict (REAL / FAKE / UNCERTAIN).", TEAL],
  ["RAG Evidence", "Retrieves a matching verified medical fact from PostgreSQL to justify the verdict.", MINT],
  ["FAISS Virality", "Flags messages similar to ones seen before, warning of viral hoaxes.", "1C7293"],
];
ai.forEach((c, i) => {
  const x = 0.6 + i * 2.97;
  card(s, x, 1.7, 2.75, 2.7);
  s.addShape(p.shapes.RECTANGLE, { x: x, y: 1.7, w: 2.75, h: 0.12, fill: { color: c[2] } });
  s.addText(c[0], { x: x + 0.22, y: 2.05, w: 2.35, h: 0.5, fontFace: HFONT, fontSize: 17, bold: true, color: c[2], margin: 0 });
  s.addText(c[1], { x: x + 0.22, y: 2.65, w: 2.35, h: 1.6, fontFace: BFONT, fontSize: 13, color: INK, margin: 0 });
});

// ===== 9. RESULTS =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "Results", "Evaluation");
card(s, 0.6, 1.7, 3.0, 2.9, DARK);
s.addText("95%", { x: 0.6, y: 2.1, w: 3.0, h: 1.0, align: "center", fontFace: HFONT, fontSize: 60, bold: true, color: MINT, margin: 0 });
s.addText("classification accuracy", { x: 0.6, y: 3.15, w: 3.0, h: 0.4, align: "center", fontFace: BFONT, fontSize: 14, color: "CADCFC", margin: 0 });
s.addText("8 / 8 functional tests passed", { x: 0.6, y: 3.75, w: 3.0, h: 0.5, align: "center", fontFace: BFONT, fontSize: 13, color: WHITE, bold: true, margin: 0 });
const mh = (t) => ({ text: t, options: { fill: { color: TEAL }, color: WHITE, bold: true, fontSize: 12, align: "center", valign: "middle" } });
const mc = (t) => ({ text: t, options: { color: INK, fontSize: 12, align: "center", valign: "middle" } });
s.addTable([
  [mh("Class"), mh("Precision"), mh("Recall"), mh("F1")],
  [mc("FAKE"), mc("0.98"), mc("0.91"), mc("0.94")],
  [mc("REAL"), mc("0.92"), mc("0.98"), mc("0.95")],
  [mc("Accuracy"), mc(""), mc(""), mc("0.95")],
], { x: 3.95, y: 1.95, w: 5.45, colW: [1.7, 1.25, 1.25, 1.25], rowH: 0.55, border: { pt: 0.5, color: "D5E1E3" }, valign: "middle" });
s.addText("Fine-tuned on a balanced, multi-topic English + Malay dataset.", { x: 3.95, y: 4.45, w: 5.45, h: 0.4, fontFace: BFONT, fontSize: 12, italic: true, color: MUTE, margin: 0 });

// ===== 10. DEMO =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "Live Demo", "In Action");
s.addText("A user forwards a suspicious health claim; RapidTruth replies in seconds with a verdict, Truth Score, evidence, and a virality alert.",
  { x: 0.6, y: 1.6, w: 4.4, h: 1.5, fontFace: BFONT, fontSize: 15, color: INK, margin: 0 });
s.addText("See PRJ-6 demo video for the full walkthrough.", { x: 0.6, y: 3.2, w: 4.4, h: 0.5, fontFace: BFONT, fontSize: 12, italic: true, color: MUTE, margin: 0 });
// mock reply card
card(s, 5.3, 1.4, 4.1, 3.9, "075E54");
s.addText("RapidTruth Health Check", { x: 5.55, y: 1.65, w: 3.6, h: 0.4, fontFace: HFONT, fontSize: 15, bold: true, color: WHITE, margin: 0 });
s.addText([
  { text: "Verdict: FAKE", options: { bold: true, color: "FF8A80", breakLine: true } },
  { text: "Truth Score: 2%", options: { color: "E8F5E9", breakLine: true } },
  { text: "", options: { breakLine: true } },
  { text: "Evidence: No scientific proof that garlic-and-lemon juice cures cancer (WHO).", options: { color: "E8F5E9", breakLine: true } },
  { text: "", options: { breakLine: true } },
  { text: "Virality Alert: seen circulating before.", options: { color: "FFE082" } },
], { x: 5.55, y: 2.15, w: 3.6, h: 2.9, fontFace: BFONT, fontSize: 13, margin: 0, valign: "top" });

// ===== 11. DEPLOYMENT (key slide) =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "Deployment: A Two-Stage Approach", "Going Live");
// stage 1
card(s, 0.6, 1.7, 2.75, 2.9);
s.addShape(p.shapes.RECTANGLE, { x: 0.6, y: 1.7, w: 2.75, h: 0.12, fill: { color: GREEN } });
s.addText("PSM 1", { x: 0.82, y: 2.0, w: 2.3, h: 0.35, fontFace: HFONT, fontSize: 16, bold: true, color: GREEN, margin: 0 });
s.addText("Evolution API Gateway", { x: 0.82, y: 2.38, w: 2.3, h: 0.4, fontFace: HFONT, fontSize: 13, bold: true, color: INK, margin: 0 });
s.addText("Deployed & tested on a dedicated number. Full pipeline works on live WhatsApp traffic.", { x: 0.82, y: 2.8, w: 2.35, h: 1.6, fontFace: BFONT, fontSize: 12.5, color: INK, margin: 0 });
// hiccup
card(s, 3.62, 1.7, 2.75, 2.9, "FCEEEA");
s.addShape(p.shapes.RECTANGLE, { x: 3.62, y: 1.7, w: 2.75, h: 0.12, fill: { color: AMBER } });
s.addText("The Hiccup", { x: 3.84, y: 2.0, w: 2.3, h: 0.35, fontFace: HFONT, fontSize: 16, bold: true, color: AMBER, margin: 0 });
s.addText("WhatsApp LID privacy", { x: 3.84, y: 2.38, w: 2.3, h: 0.4, fontFace: HFONT, fontSize: 13, bold: true, color: INK, margin: 0 });
s.addText("WhatsApp masks senders' real numbers (LID). The unofficial gateway cannot reply to masked senders — a gateway limit, not a pipeline flaw.", { x: 3.84, y: 2.8, w: 2.35, h: 1.7, fontFace: BFONT, fontSize: 12.5, color: INK, margin: 0 });
// stage 2
card(s, 6.64, 1.7, 2.75, 2.9, "E6F4F1");
s.addShape(p.shapes.RECTANGLE, { x: 6.64, y: 1.7, w: 2.75, h: 0.12, fill: { color: TEAL } });
s.addText("PSM 2", { x: 6.86, y: 2.0, w: 2.3, h: 0.35, fontFace: HFONT, fontSize: 16, bold: true, color: TEAL, margin: 0 });
s.addText("WhatsApp Business Cloud API", { x: 6.86, y: 2.38, w: 2.35, h: 0.55, fontFace: HFONT, fontSize: 13, bold: true, color: INK, margin: 0 });
s.addText("Official Meta API delivers verified sender numbers — removes the LID limit. Scalable public deployment.", { x: 6.86, y: 2.95, w: 2.35, h: 1.6, fontFace: BFONT, fontSize: 12.5, color: INK, margin: 0 });
s.addText("→", { x: 3.3, y: 2.9, w: 0.35, h: 0.5, align: "center", fontSize: 24, bold: true, color: MUTE, margin: 0 });
s.addText("→", { x: 6.32, y: 2.9, w: 0.35, h: 0.5, align: "center", fontSize: 24, bold: true, color: MUTE, margin: 0 });

// ===== 12. LIMITATIONS & FUTURE =====
s = p.addSlide(); s.background = { color: WHITE };
header(s, "Limitations & Improvements", "Reflection");
const lim = [
  "Training data still leans towards COVID-19 topics.",
  "Keyword-based evidence retrieval; could upgrade to semantic (pgvector) search.",
  "Expand Malay dataset and add Mandarin / Tamil support.",
  "Add an admin dashboard to monitor usage and update the fact base.",
];
lim.forEach((t, i) => s.addText(t, { x: 0.7, y: 1.7 + i * 0.8, w: 8.6, h: 0.7, fontFace: BFONT, fontSize: 14.5, color: INK, bullet: { code: "2022", indent: 18 }, margin: 0 }));

// ===== 13. CONCLUSION =====
s = p.addSlide(); s.background = { color: DARK };
s.addText("Conclusion", { x: 0.7, y: 0.7, w: 9, h: 0.8, fontFace: HFONT, fontSize: 36, bold: true, color: WHITE, margin: 0 });
s.addText([
  { text: "RapidTruth delivers instant, evidence-based health fact-checking inside WhatsApp, in English and Malay.", options: { breakLine: true, color: "CADCFC" } },
  { text: "", options: { breakLine: true } },
  { text: "A fine-tuned BERT model (95% accuracy), RAG evidence, and FAISS virality combine in one bilingual, multimodal system — all objectives met.", options: { breakLine: true, color: "CADCFC" } },
  { text: "", options: { breakLine: true } },
  { text: "Public deployment proceeds to the official WhatsApp Business Cloud API in PSM 2.", options: { color: MINT, bold: true } },
], { x: 0.72, y: 1.8, w: 8.6, h: 2.6, fontFace: BFONT, fontSize: 17, margin: 0 });

// ===== 14. THANK YOU =====
s = p.addSlide(); s.background = { color: DARK };
s.addShape(p.shapes.OVAL, { x: 7.8, y: 2.8, w: 3.6, h: 3.6, fill: { color: TEAL, transparency: 55 } });
s.addText("Thank You", { x: 0.7, y: 2.0, w: 9, h: 1.0, fontFace: HFONT, fontSize: 48, bold: true, color: WHITE, margin: 0 });
s.addText("Questions & Discussion", { x: 0.72, y: 3.0, w: 9, h: 0.5, fontFace: BFONT, fontSize: 18, color: "CADCFC", margin: 0 });

p.writeFile({ fileName: "C:/Users/Admin/Documents/RapidTruth/RapidTruth_Slides.pptx" }).then(f => console.log("WROTE " + f));
