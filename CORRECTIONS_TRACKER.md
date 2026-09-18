# RapidTruth PSM2 — Corrections Tracker (W08 SV feedback + Khuhan format)

> ⚠️ **AI-detection note:** The SV runs Turnitin + AI check BEFORE signing and is most worried about a high AI score. Mechanical fixes (moving sections, formatting, deleting tables, fixing numbers) are safe. Any **prose** I draft you must **rephrase in your own words** before submission — and be able to explain it.

## ORDER OF ATTACK

### 1. Delete old Table 5.1 + fix all "95%" strays  ✅ DONE
- [x] Delete PSM1 "BERT Classification (Validation Set)" table + its 2 paragraphs
- [x] Fix "~95%" in Ch5 Summary, Conclusion strengths, Abstract (EN+Malay) → macro-F1 0.927 / balanced acc 0.932 (92.9%)
- [x] Fix the paragraph that referenced the deleted table
- [x] (bonus) Abstract "Evolution API" → "WhatsApp Business Cloud API"

### 2. Structural moves — "nothing after Summary"  ✅ DONE
- [x] Dataset Construction → Chapter 3 (now §3.4, auto-renumbered)
- [x] Message-handling flow → Chapter 4 (Design), before Summary
- [x] Dataset Enhancement / 3-model / confusion / user study → Chapter 5, BEFORE Summary
- [x] Public deployment → Chapter 5, before Summary
- [x] Every chapter: Summary is now the LAST subsection
- [ ] (remaining) Chapters start on NEW page; finer Ch5 ordering (Public Deploy next to Deploy) — fold into Item 4
- [ ] NOTE: moved tables need caption renumber (Table 2.1→3.x) — handled in Item 4 (caption fields)

### 3. User study → rename "User Experience", rework  ✅ DONE
- [x] Renamed → "User Experience" (in Ch5, before Summary)
- [x] Aggregated all 60 → 3 PIE charts with % (before / bot verdict / share)
- [x] Demographics as sub-figures (a) Age, (b) Language, one caption
- [x] Main claim: before-bot 41.7% "unsure" → bot only 1.7% uncertain = tool helped
- [x] Explained how the 2-question Likert means were computed (e.g. Accuracy=(4.2+4.3)/2)
- [x] Likert chart now VERTICAL with B&W hatch patterns (also satisfies part of Item 4)
- [x] Re-added Google Sheets citation
- [ ] Raw per-message counts → Appendix C table (in Item 5)

### 4. Formatting pass  ◑ MOSTLY DONE
- [x] Repeat header row on every table spanning pages
- [x] Table headers bold + shaded background (grey, B&W-safe)
- [x] Chapters start on a new page
- [x] Fixed caption NUMBERING — Table 3.2/3.3, 5.2/5.3/5.4, no collisions; in-text refs updated to match
- [x] Bar charts VERTICAL + B&W hatch patterns (done in Item 3 for the Likert chart)
- [ ] Equations on own line, numbered (Eq 1/2) — YOU are doing this in Word
- [x] Thin black border around all figures (0.5pt)
- [x] 3-decimal consistency in-text (0.533/0.927, 0.537/0.932)
- [x] Pseudocode monospace + indentation; Ch4 spacing (new-page); figures capped to 6.0in (fit margin)
- [ ] ⚠️ LIMITATION: PSM2 captions are plain text, so they won't auto-appear in the
      List of Tables/Figures. (Word SEQ fields rendered unreliably; plain-text numbers
      are correct + verifiable instead.) Fix in Word via References→Insert Caption, or accept.

### 5. Additions  ✅ DONE (folded into report)
- [x] Appendix A: Test Plan + Participant Briefing (in report)
- [x] Appendix B: Questionnaire (11 Qs + test grids, in report)
- [x] Appendix C: Raw results tables (demographics, Part 2 aggregate, Likert means)
- [x] Appendix D: User Manual · Appendix E: Setup (dev) · Appendix F: Dataset Sample
- [x] ~~Tester screenshots~~ IGNORED per user
- [ ] GitHub: source code + dataset + DB dump, link in report  ← you upload

### 6. Requirements  ◑ MOSTLY DONE
- [x] Software table: exact versions (0.115.0 etc.); added scikit-learn + NumPy; Evolution→Cloud API
- [x] Hardware table: DEV machine specs (Ryzen 7 7800X3D, RTX 5070, 32GB DDR5, MSI B850M, NVMe+SSD)
- [x] Gantt rebuilt: Agile phases (Planning→Deployment), PSM1+PSM2, milestones as triangles, in-margin; swapped into §2.8 (Figure 2.9)

### 7. Technical depth  ✅ (mostly)
- [x] AI component: HOW Tesseract / PyMuPDF / trafilatura extract (paragraph added)
- [x] scikit-learn added (Requirements + References)
- [x] Deployment diagram added (Figure 5.1); Ch5 figures renumbered 5.1–5.6
- [x] Confusion counts for all 3 models (M1/M2/M3) added to Ch5
- [x] 17.7% Malay caveat (added earlier in Ch5)
- [ ] Input/output & process-flow screenshots — need app screenshots (optional)

### 9b. Abstract objectives + Agile  ✅ added (EN + MS)

### 8. Conclusion (Ch6)  ✅ DONE
- [x] Strengths (+ UX value: users moved from unsure to a decision; Malay support)
- [x] Weaknesses (COVID-heavy dataset, keyword RAG, small no-ground-truth user study)
- [x] Future work / improvements (pgvector, expand data, dashboard, more languages)
- [x] Contribution tied to the 3 objectives (achieved, with numbers)
- [x] Summary = high-level only (detailed numbers moved to Contribution)

### 9. Abstract  ✅ (done in Item 1 — 95% fixed, Cloud API; objectives/Agile could still be added)

### 10. References  ◑
- [x] Added scikit-learn (Pedregosa 2011), PyTorch (Paszke 2019), Python, Docker — with access dates
- [ ] Add access dates to any remaining web sources (minor)

### 11. Front matter  ⚠️ YOU (Word) — form pages are tables/text-boxes, safest edited by hand
- [ ] Title: drop stray Enter (3 lines → shorter); name at bottom + signature line; tick "Tidak Terhad"; fix CGPA; remove duplicate declaration; dates blank for SV

### 12. IEEE technical paper  ✅ DRAFTED (v4)
- [x] Rebuilt on Khuhan's structure, 2-col: Abstract, Keywords, I Intro, II Related Work,
      III Methodology (A/B/C), IV Results, V Discussion, VI Conclusion, References + Table I/II
- [ ] (optional) expand to ~4 pages; add figures; verify against ULearn template if SV insists

### 13. Submission
- [ ] Turnitin + AI check (early, before sign)
- [ ] Final → OneDrive + ULearn + e-Thesis; target 80–90 pages
