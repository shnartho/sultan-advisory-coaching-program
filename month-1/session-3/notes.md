# Month 1, Session 3: Coach's Teaching Notes
"How Modern Tech & AI Companies Actually Operate"

## Pre-Session Preparation (30 min before)

- [ ] Review [README.md](/month-1/session-3/README.md) for learning objectives
- [ ] Run the Python exercise locally: `python3 python_exercise.py`
- [ ] Prepare 2–3 real-world startup examples (Airbnb, Stripe, OpenAI, ChatGPT)
- [ ] Have a whiteboard/screen ready to draw retention curves
- [ ] Prepare 1–2 questions about the student's current company

---

## Session Flow (90 minutes)

### **0–10 min: Icebreaker & Context Setting**

**Goal:** Warm up, build connection, establish why this session matters.

**Script:**
> "Welcome to Session 3. By now, you understand your tech learning gap and have your workspace set up. Today's question: *Why do some tech companies grow 10x faster than traditional businesses, even with the same founding team and capital?*
> 
> The answer is in this session. And it's going to fundamentally change how you think about business."

**Activity:** Ask:
- "Tell me about the last tech company you used. How often did you use it? Why did you keep using it?"
- "Now think about a service you used for a week and never went back. Why?"

**Transition:** "What you just described—why you kept using one app and abandoned another—is called *retention*. And retention is the #1 metric that separates successful tech companies from dead ones."

---

### **10–25 min: Engineering Teams & Product Lifecycle**

**Goal:** Show the structural differences between traditional and tech companies.

**Teaching Points:**

1. **Traditional Org Chart (Fortune 500)**
   ```
   CEO
   ├── CTO / VP Engineering (reports to CFO)
   ├── Chief Product Officer (reports to CEO)
   ├── CMO / Head of Sales (reports to CEO)
   └── CFO (reports to Board)
   
   Problem: Silos. Product team doesn't talk to engineering.
            Business team makes decisions in a vacuum.
   ```

2. **Modern Startup Org (Stripe, Airbnb, etc.)**
   ```
   Founder/CEO
   ├── Product Lead (owns vision + roadmap)
   ├── Tech Lead (owns architecture + hiring)
   ├── Growth Lead (owns metrics + activation)
   └── Operations (finance, hiring, compliance)
   
   Benefit: Cross-functional pods. Product talks to engineering daily.
            Decisions are data-driven, not political.
   ```

3. **Product Lifecycle (The Core Value Loop)**

   **Draw this on the board:**

   ```
   PHASE 1: Problem Discovery (3–6 months)
   ├─ Interview 100 customers
   ├─ Identify top pain point
   ├─ Build 10 prototypes
   └─ Kill 9, keep 1 that people use
   
   PHASE 2: MVP Launch (1–2 months)
   ├─ Strip to minimal feature set
   ├─ Launch to 100 beta users
   └─ Iterate weekly on feedback
   
   PHASE 3: Product-Market Fit (3–9 months)
   ├─ Retention > 25% weekly DAU
   ├─ 10%+ monthly growth
   └─ Customers are "pulling" your product
   
   PHASE 4: Scale (1–3 years)
   ├─ Acquire customers profitably
   ├─ Automate operations, hire teams
   └─ Expand to adjacent markets
   ```

   **Key Insight:** "Traditional business would spend 12 months planning Phase 2. Tech companies do it in 1–2 weeks because they can test faster."

4. **Why Traditional Business Fails in Tech**

   | Dimension | Traditional | Tech |
   |-----------|-------------|------|
   | **Planning** | 12-month waterfall | 2-week sprints |
   | **Decisions** | Consensus, slow | Data-driven, fast |
   | **Quality** | "Perfect" before launch | 70% shipped, iterate |
   | **Customer** | Long sales cycles | Direct feedback |
   | **Failure** | Career damage | Expected; learning |

---

### **25–40 min: Cloud Economics & Burn Rate**

**Goal:** Show why startups must move fast (financial pressure).

**Teaching Points:**

1. **Old Model: On-Premise Servers**
   ```
   Cost Structure:
   - Buy $500K server today
   - Hire sysadmin ($100K/yr)
   - Fixed cost whether you have 10 users or 10,000
   - Scaling takes 3 months (order hardware, install)
   
   Problem: High capital cost upfront
           Slow to scale
           Dead weight if product fails
   ```

2. **New Model: Cloud (AWS, GCP, Azure)**
   ```
   Cost Structure:
   - Pay $0 today
   - Pay as you scale: $100/month → $10K/month as users grow
   - Scaling is instant (auto-scaling, containers)
   
   Benefit: Low risk. If product fails, you only lost operating costs.
            Can start a company with $500K instead of $5M.
   ```

3. **Startup Unit Economics (Critical!)**

   **Ask:** "If I burn $10,000/week and have $500K funding, how long can I last?"
   - Expected answer: 50 weeks
   - Follow-up: "What if retention is bad, and I'm losing 50 users per week to churn? Do I have time to fix it?"

   **Concept: Burn Rate Pressure**
   ```
   If you burn $10K/week with $500K runway = 50 weeks to prove PMF
   
   Timeline:
   - Week 0–4: MVP launch, churn is high, users leave
   - Week 5–8: Iterations improve retention, growth stabilizes
   - Week 9–16: Hit PMF signal (25% retention), growth accelerates
   - Week 17–50: Scale aggressively
   
   If you don't hit PMF by Week 20, you're in trouble.
   Traditional business would spend 12 months planning—you have 20 weeks to survive.
   This is why startups move fast.
   ```

4. **Real-World Example: ChatGPT**
   - Launched Nov 30, 2022: $0 revenue
   - 1M users in 5 days (insane retention signal)
   - OpenAI had capital to burn, but that speed proved massive market demand
   - By Jan 2023, it was clear: Product-Market Fit achieved

---

### **40–60 min: Python Exercise Demo**

**Goal:** Make retention curves concrete. Live-code or run the simulation.

**Flow:**

1. **Show the Code Structure**
   ```python
   class StartupSimulator:
       def weekly_retention(self, week):
           # Week 0–4: Retention 20% (product not ready)
           # Week 5–8: Retention 25–30% (iterations improve it)
           # Week 9+: Retention 35%+ (PMF achieved)
       
       def weekly_iteration_impact(self, week):
           # Week 1–4: Onboarding optimization (+5% engagement)
           # Week 5–8: Social features (+10% engagement)
           # Week 9–12: Mobile UX (+8% engagement)
   ```

2. **Run the Simulation**
   ```bash
   cd month-1/session-3/exercises
   python3 python_exercise.py
   ```

3. **Analyze the Output Together**
   - **Week 0:** 100 users, 100% retention (day 1, everyone's there)
   - **Week 1–4:** Churn accelerates (retention 20%), DAU drops from 100 → 20
   - **Week 5–8:** Iterations improve retention (25–30%), DAU stabilizes
   - **Week 9:** PMF signal! Retention ≥ 25%. Now growth accelerates.
   - **Week 10–24:** DAU grows because viral loops kick in

4. **Ask:** "What does this teach you?"
   - Expected: "Early users churn. Only by iterating do you keep them."
   - Deepen: "In traditional business, would you launch if 70% of customers left in Week 1?"
   - Insight: "In tech, that's *normal*. It means your product isn't ready. So you iterate."

---

### **60–80 min: Real-World Examples & Q&A**

**Story 1: Airbnb (2009–2011)**
- **Problem:** Expensive hotels, boring travel
- **MVP:** Photos of 50 NYC apartments. Literally hand-picked by founders.
- **Week 1 retention:** Probably 15–20% (new idea, no network effects)
- **What they did:** Went to NYC, met hosts, improved photos, added reviews
- **PMF breakthrough:** Year 2. At 25% weekly retention, they knew they had something.
- **Result:** $20M Series A. Now $200B company.
- **Lesson:** Even great teams take 2 years to hit PMF. But the process is the same.

**Story 2: Stripe (2010–2012)**
- **Problem:** Payment processing took 3 months, was complicated
- **MVP:** Simple API. 6 weeks to launch. 70% of a full payment platform.
- **Week 1 retention:** Developers loved it. 30%+ weekly retention (high for developer tools).
- **What they did:** Iterated on API, pricing, documentation. Listened to developers.
- **PMF breakthrough:** Year 1. Developers were "pulling" their product.
- **Result:** $2M Series A. Now worth $95B.
- **Lesson:** When you solve a real problem for a focused user, retention is high from day 1.

**Story 3: OpenAI GPT-3 & ChatGPT (2020–2023)**
- **Problem:** GPT-3 was powerful but hard to use. Only for developers.
- **MVP:** ChatGPT. Free. No login required. Simple interface.
- **Week 1 retention:** 1M users in 5 days. Probably 50%+ weekly retention.
- **What they did:** Iterated on capabilities, speed, accuracy. Added features.
- **PMF breakthrough:** Day 1. Retention signal was immediate.
- **Result:** Series C at $80B+ valuation.
- **Lesson:** When a technology is truly transformative, users know immediately.

**Open Q&A:**
- "Why do VCs invest right after PMF signal, not before?" → "Because retention proves market demand."
- "Can you have high retention with a bad product?" → "Very rare. If retention is high, the product is solving something real."
- "Should startups aim for profitability or growth?" → "Growth first. Profitability comes after PMF."

---

### **80–90 min: Assignment & Next Session Preview**

**Assignment (Due 1 week from today):**

1. **Complete the Python exercise**
   - Modify the simulator or choose a custom scenario (Option A, B, or C)
   - Answer all 6 reflection questions
   - Submit: `solutions/solution_[your_name].py`

2. **One-page memo:** "Why Retention Matters More Than Features"
   - Use insights from the simulation
   - Connect to a real company (Airbnb, Stripe, ChatGPT, or your own)
   - 500 words max

3. **Preparation for Session 4:**
   - Think about your workspace setup
   - List tools you currently use (email, Slack, Google Workspace, etc.)
   - What's your tech debt? (What tools slow you down?)

**Next Session (Month 1, Session 4):**
> "Modern Executive Workspace Setup"
> 
> We'll configure:
> - GitHub account (version control, portfolio)
> - VS Code + AI extensions (your IDE for the year)
> - Notion (personal knowledge base, project management)
> - Make.com and Zapier (automation accounts—preview of Month 3)

---

## Common Misconceptions to Address

1. **"If my product is good, users will stay"**
   - Reality: Even great products have 20% Week 1 retention. User behavior is irrational.
   - Fix: Measure retention. Iterate on onboarding, education, feature clarity.

2. **"More features = higher retention"**
   - Reality: Features confuse users. Simplicity > complexity.
   - Fix: A/B test every feature. If retention doesn't improve, don't ship it.

3. **"We need to build the perfect MVP first"**
   - Reality: 70% good-enough MVP wins over 100% perfect product that's late.
   - Fix: Ship fast. Learn from users. Iterate weekly.

4. **"Burn rate doesn't matter if we have enough runway"**
   - Reality: Burn rate creates urgency, which creates speed, which creates learning.
   - Fix: Move fast. Use runway as a forcing function, not a safety net.

5. **"Traditional business and tech business are the same"**
   - Reality: They operate under completely different assumptions.
   - Fix: Unlearn BBA lessons about planning, perfection, and hierarchy.

---

## Coach's Reflection (For Next Month's Prep)

After this session:
- [ ] Did the student understand retention curves?
- [ ] Can they explain PMF in their own words?
- [ ] Do they see why burn rate creates pressure to move fast?
- [ ] Are they ready to unlearn traditional business instincts?

**Notes for next session:**
- [Coach fills this in based on student's response]

---

## Resources to Share

**Books:**
- *The Lean Startup* by Eric Ries (1-hour summary: how rapid iteration replaces planning)
- *Zero to One* by Peter Thiel (Chapter on startup timing and market timing)

**Articles:**
- Paul Graham: "Startup = Growth" (Y Combinator, 2012)
- Sequoia: "Capital Allocation" (How to think about runway and burn)

**Videos:**
- Airbnb founding story (20 min)
- Stripe launch story (15 min)
- ChatGPT's journey to 1M users (8 min)

**Tools to Explore:**
- Google Sheets: "Startup Financial Model Template" (how to track burn rate)
- Amplitude or Mixpanel: Product analytics (how tech companies track retention)

---

**Last Updated:** Dec 11, 2026
