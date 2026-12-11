# Quick Start Guide: 12-Month AI Executive Coaching Program

## 📂 Project Structure at a Glance

```
sultan-advisory-student-omar/
├── README.md                           # Main program overview & syllabus
├── QUICKSTART.md                       # This file
├── month-1/
│   ├── session-1/ ... session-4/       # 4 sessions in Month 1
│   └── session-3/                      # ⭐ PYTHON EXERCISE (THIS MONTH)
│       ├── README.md                   # Session objectives
│       ├── notes.md                    # Coach teaching notes
│       ├── exercises/
│       │   ├── python_exercise.py      # 🐍 Main exercise (runnable!)
│       │   ├── startup_simulation.json # Output data from exercise
│       │   └── solutions/
│       │       └── solution_template.py # Student submission template
│       └── resources/                  # Links, articles, videos (placeholder)
├── month-2/ ... month-12/              # Future months (skeleton created)
├── shared_resources/
│   ├── config.py                       # Shared utilities & constants
│   ├── progress_tracker.md             # Track student progress
│   ├── templates/                      # Reusable templates (placeholder)
│   └── datasets/                       # Shared datasets (placeholder)
└── student_portfolio/                  # Capstone project outputs (Month 6+)
```

---

## 🚀 For the Coach: How to Use This Program

### **Before Each Session:**

1. **Review the session materials:**
   ```bash
   cd month-{X}/session-{Y}
   cat README.md        # Learning objectives
   cat notes.md         # Teaching notes & talking points
   ```

2. **Run the Python exercise locally:**
   ```bash
   cd month-{X}/session-{Y}/exercises
   python3 python_exercise.py    # Outputs simulation + JSON data
   ```

3. **Prepare discussion examples:**
   - Real startups that illustrate the concept
   - Questions to test student understanding
   - Common misconceptions to address

### **During the Session:**

1. Teach using the notes in `notes.md` (90-min flow structure provided)
2. Run the Python exercise live as a demo
3. Answer questions, share real-world stories
4. Assign the student the exercise + reflection questions

### **After the Session:**

1. Student submits: `solutions/solution_[name].py`
2. Coach reviews using grading criteria in solution template
3. Update: `shared_resources/progress_tracker.md`
4. Schedule next session

---

## 🎓 For the Student: How to Complete the Program

### **Month 1, Session 3: NOW (Startup MVP Lifecycle)**

**Step 1: Attend Session 3 (90 min)**
- Learn about retention curves, PMF signals, burn rate
- Watch the Python simulation demo
- Understand why tech companies move fast

**Step 2: Run the Exercise (20 min)**
```bash
cd month-1/session-3/exercises
python3 python_exercise.py
```
- See 24-week startup simulation
- Understand retention dynamics
- Read reflection questions at the end

**Step 3: Complete Assignment (1–2 hours)**
1. Copy the solution template:
   ```bash
   cp solutions/solution_template.py solutions/solution_[your_name].py
   ```

2. Modify your simulation (pick one scenario):
   - **Option A:** Different burn rate + runway
   - **Option B:** Better product (higher initial retention)
   - **Option C:** Compare 3 scenarios side-by-side

3. Answer all 6 reflection questions

4. Submit to your coach

**Step 4: Optional Bonus**
- Implement a new feature (pivoting logic, fundraising, competition, etc.)
- Write a one-page memo: "Why Retention Matters More Than Features"

---

## 📊 Month 1, Session 3: Python Exercise

### **What It Does:**
Simulates a tech startup's 24-week journey from MVP launch to product-market fit (PMF).

### **Key Insights:**
- **Weeks 1–8:** Retention is low (20%) → Users churn
- **Week 9:** Retention crosses 25% → PMF signal achieved!
- **Weeks 10–24:** Growth accelerates (viral loops kick in)

### **To Run It:**
```bash
cd month-1/session-3/exercises
python3 python_exercise.py
```

### **What You'll See:**
- Week-by-week DAU (Daily Active Users)
- Retention rate progression
- Engagement improvements from product iterations
- Runway calculation
- Growth rate analysis
- 6 reflection questions to answer

### **Example Output:**
```
Week 0: 100 DAU, 100% retention
Week 1: 30 DAU, 20% retention (70% churn!)
Week 5: 0 DAU, 22.5% retention (still churning)
Week 6: 0 DAU, 25.0% retention ← PMF ACHIEVED!
Week 24: 0 DAU, 40% retention (would grow if we keep iterating)
```

---

## 🎯 Key Concepts (Cheat Sheet)

| Term | Meaning | Why It Matters |
|------|---------|----------------|
| **DAU** | Daily Active Users | Measure how many people use your product today |
| **Retention** | % of users who return next time | The #1 signal of product-market fit |
| **PMF** | Product-Market Fit | When users want your product as much as you want to build it (25%+ retention) |
| **Churn** | 1 - Retention; % who don't come back | High churn = wrong product |
| **LTV** | Lifetime Value | Total $ a customer generates |
| **CAC** | Customer Acquisition Cost | $ spent to acquire one customer |
| **Burn Rate** | $ spent per month | How long your funding lasts |
| **Runway** | Months until money runs out | Pressure to reach PMF before cash depletes |
| **MVP** | Minimum Viable Product | Smallest version that proves the idea (not "complete") |

---

## 🔗 How This Connects to Future Months

**Month 1:** Understand tech fundamentals (← **YOU ARE HERE**)
- Session 3: How companies operate (retention, PMF, burn rate)
- Session 4: Set up your tools (GitHub, VS Code, automation accounts)

**Month 2:** Master AI
- Prompt engineering, LLMs, custom AI assistants

**Month 3:** Automate workflows
- Build your first automation with Make/Zapier

**Month 4:** Analyze data
- SQL queries, dashboards, business metrics

**Month 5–6:** Build a capstone project
- AI + automation + analytics combined into one portfolio piece

**Month 7–12:** Market yourself & land a job
- LinkedIn, resume, portfolio, interviews, negotiation

**Month 13+:** Excel in your new role
- Accelerate from individual contributor → manager

---

## 📚 Resources for Session 3

**Books:**
- *The Lean Startup* by Eric Ries
- *Zero to One* by Peter Thiel

**Articles:**
- Y Combinator: "Startup School" (free online course, 1-hour overview)
- Paul Graham: "How to Start a Startup"
- Sequoia: "Capital Allocation" for startups

**Videos:**
- Airbnb founding story (20 min)
- Stripe launch walkthrough (15 min)
- OpenAI CEO on how ChatGPT iterated (30 min)

---

## ✅ Deliverables Checklist (Month 1, Session 3)

Before you submit, verify:

- [ ] Code runs without errors: `python3 python_exercise.py`
- [ ] You understand retention curves (can explain to a friend)
- [ ] All 6 reflection questions are answered
- [ ] You chose one custom scenario (A, B, or C)
- [ ] You modified the base simulation OR added a new feature
- [ ] File is saved: `solutions/solution_[your_name].py`

---

## 🆘 Troubleshooting

**Q: "python3 not found"**
A: Mac/Linux: Try `which python3`. Windows: Use `python` instead.

**Q: "Module not found" error**
A: Run from the correct directory. `cd` to `month-1/session-3/exercises/` first.

**Q: "I don't understand retention curves"**
A: Read the Python exercise comments. The code explains it step-by-step.

**Q: "What do I write in the reflection questions?"**
A: Be honest. If you don't know, make an educated guess and explain your thinking.

**Q: "Can I modify the Python code?"**
A: Yes! That's the bonus part. Add features, change parameters, experiment.

---

## 🎓 Next Steps After This Session

1. **Submit your solution** to your coach within 1 week
2. **Read** coach's feedback on your submission
3. **Prepare** for Month 1, Session 4: Modern Executive Workspace Setup
   - Clean up your current tools
   - Think about tech debt you want to eliminate
4. **Schedule** Session 4 on your calendar

---

## 📞 Questions?

- **If unclear on the Python exercise:** Read the in-code comments first (they're detailed)
- **If unclear on concepts:** See `notes.md` for teaching points and examples
- **If stuck on reflection questions:** Think about your current job and apply the concepts

---

## 🌟 Success Looks Like

By the end of Month 1, Session 3, you should be able to:

✅ Explain what "retention" means and why it matters  
✅ Describe Product-Market Fit in your own words  
✅ Understand why startups move fast (burn rate pressure)  
✅ See why traditional business planning fails in tech  
✅ Run Python code and analyze the output  
✅ Think like a founder (even though you're becoming an executive)  

---

**Last Updated:** December 11, 2026  
**Program Version:** 1.0  
**Status:** Ready for Month 1, Session 3
