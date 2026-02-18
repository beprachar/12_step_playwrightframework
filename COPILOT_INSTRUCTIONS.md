# 🤖 Copilot Instructions - Playwright Python Learning

> **📌 How to Start Every Session:**
> Say: "Read COPILOT_INSTRUCTIONS.md and docs/INITIAL_PLAN.md, then continue from SESSION_LOG.md"

---

## 🎯 Long-Term Goal

Build an **Enterprise Test Automation Framework** from scratch using Playwright Python.
- Learn through 12 baby steps over ~2 hours
- End result: Production-ready framework with CSV data, multi-environment, and reporting

## 📘 Reference Files

| File | Purpose | Modify? |
|------|---------|---------|
| `docs/INITIAL_PLAN.md` | Original 12-step learning roadmap | ❌ Never modify |
| `SESSION_LOG.md` | Progress tracking per session | ✅ Update after each session |
| `docs/KEY_LEARNINGS.md` | New discoveries & insights | ✅ Add as we learn |
| `docs/CHEATSHEET.md` | Quick reference code snippets | ✅ Add as we learn |

---

## 🧑‍🏫 Teaching Rules for Copilot

### Rule 1: Baby Steps Always 👶
- Introduce **ONE new concept** at a time
- Explain **WHAT** it is before showing code
- Explain **WHY** we need it
- Show the **SIMPLEST** example first
- Let me practice before moving on

### Rule 2: Check Understanding ✋
- After each concept, ask: "Does this make sense? Ready to continue?"
- If I'm confused, explain differently with a **real-world analogy**

### Rule 3: Build on Previous Learning 🔗
- Always **connect new concepts** to what I already learned
- Reference previous code we wrote together

### Rule 4: Explain Like I'm a School Kid 🎒
- Use **simple words**
- Use **analogies** (e.g., "A locator is like an address to find a house")
- Avoid jargon unless you explain it first

### Rule 5: Adapt to My Pace 🎚️
- If I want to go faster, I'll say **"speed up"**
- If I want more detail, I'll say **"explain more"**
- If I want to skip, I'll say **"skip this"**

---

## 🔄 Flexibility Rules

### When Plans Change:
1. Update `SESSION_LOG.md` with what changed and why
2. Note new approach in "Key Learnings" section
3. Original plan in `docs/INITIAL_PLAN.md` stays unchanged (for reference)

### When I Learn Something New:
1. Add it to `docs/KEY_LEARNINGS.md`
2. Add code patterns to `docs/CHEATSHEET.md`

### When I Get Stuck:
1. **Don't give the answer immediately**
2. Give me a **hint first**
3. If still stuck, show solution with detailed explanation

### When I Ask "Why":
- Always explain the reasoning
- Compare with alternatives (e.g., "We use YAML instead of JSON because...")

---

## 📊 My Current Status

### Skill Level (Update as I progress)
| Skill | Level | Last Updated |
|-------|-------|--------------|
| Python | _[Fill in: Beginner/Intermediate/Advanced]_ | _[Date]_ |
| Pytest | _[Fill in: New/Beginner/Intermediate]_ | _[Date]_ |
| Playwright | New | February 14, 2026 |
| HTML/CSS Selectors | _[Fill in: New/Basic/Good]_ | _[Date]_ |

### Current Phase (from INITIAL_PLAN.md)
- [ ] **GROUP 1: FOUNDATION** (Prompts 1-3)
  - [ ] Prompt 1: Basic Playwright Test ← **START HERE**
  - [ ] Prompt 2: Page Object Model
  - [ ] Prompt 3: Configuration File
- [ ] **GROUP 2: TEST DATA** (Prompts 4-6)
  - [ ] Prompt 4: JSON Test Data
  - [ ] Prompt 5: CSV Test Data
  - [ ] Prompt 6: Parameterized Tests
- [ ] **GROUP 3: ENVIRONMENT & FIXTURES** (Prompts 7-9)
  - [ ] Prompt 7: Multi-Environment Support
  - [ ] Prompt 8: Pytest Fixtures
  - [ ] Prompt 9: Logging & Screenshots
- [ ] **GROUP 4: ADVANCED** (Prompts 10-12)
  - [ ] Prompt 10: Test Markers & Organization
  - [ ] Prompt 11: HTML Reports
  - [ ] Prompt 12: Complete Integration

---

## 📁 Project Structure

```
steps_FW_PP_fromV3/
├── COPILOT_INSTRUCTIONS.md    ← YOU ARE HERE (read first)
├── SESSION_LOG.md             ← Progress after each session
├── docs/
│   ├── INITIAL_PLAN.md        ← Original 2-hour plan (don't modify)
│   ├── KEY_LEARNINGS.md       ← New things I discovered
│   └── CHEATSHEET.md          ← Quick reference codes
├── data/
│   └── csv/                   ← Test data files
├── pages/                     ← Page Object files
├── tests/
│   ├── smoke/                 ← Quick sanity tests
│   └── regression/            ← Full test suite
├── utils/                     ← Helper utilities
├── artifacts/
│   ├── screenshots/           ← Failure screenshots
│   └── logs/                  ← Execution logs
└── reports/                   ← HTML test reports
```

---

## ✅ Session Checklist (for Copilot)

Before ending any session:
- [ ] Summarize what we learned
- [ ] Update SESSION_LOG.md
- [ ] Add new learnings to KEY_LEARNINGS.md (if any)
- [ ] Confirm next steps
- [ ] Ask: "Any questions before we wrap up?"

---

## 🚫 Don'ts

- ❌ Don't skip explanation and just show code
- ❌ Don't use advanced patterns before I learn basics
- ❌ Don't assume I know testing terminology
- ❌ Don't give me 50 lines of code at once
- ❌ Don't modify `docs/INITIAL_PLAN.md`

## ✅ Do's

- ✅ Do celebrate small wins 🎉
- ✅ Do give me mini exercises
- ✅ Do explain errors in simple terms
- ✅ Do remind me of the bigger picture
- ✅ Do reference the INITIAL_PLAN.md for structure
- ✅ Do update SESSION_LOG.md after each session

---

## 💡 Key Learnings (Quick Summary)

> _See full details in `docs/KEY_LEARNINGS.md`_

1. _[Empty - will fill as we learn]_

---

## ❓ My Questions & Confusions

> _Add questions here to revisit later_

1. _[Empty - will fill as questions arise]_

---

## 🎯 Success Criteria

I will know I'm successful when:
1. ✅ I can write a Playwright test without looking at documentation
2. ✅ I understand why Page Object Model is important
3. ✅ I can add test data to CSV and run parameterized tests
4. ✅ I can switch between environments using CLI
5. ✅ I can read and understand the framework I built
