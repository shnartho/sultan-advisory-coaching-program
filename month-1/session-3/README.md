# Month 1, Session 3: How Modern Tech & AI Companies Actually Operate

## Learning Objectives

By the end of this session, the student will understand:

1. **Engineering Team Structures** – How product, engineering, design, and ops collaborate
2. **Product Lifecycle** – MVP → PMF → scale (the real playbook of tech companies)
3. **Cloud Economics** – Why startups run lean and how infrastructure costs impact unit economics
4. **Tech vs. Traditional Business** – Why BBA instincts fail in tech and what to unlearn
5. **Decision-Making Cultures** – How data-driven, rapid-iteration mindsets differ from waterfall planning

---

## Key Concepts to Teach

### 1. Modern Engineering Teams

**Traditional Org Chart (Fortune 500):**
```
CEO
├── CTO / VP Engineering
│   ├── Director (Backend)
│   ├── Director (Frontend)
│   ├── Director (Ops/Infrastructure)
│   └── Director (QA)
├── Chief Product Officer
│   ├── Senior PM (Platform)
│   ├── PM (Growth)
│   └── PM (Analytics)
└── CFO, CMO, COO (separate silos)
```

**Modern Tech Startup Org Chart:**
```
Founder/CEO
├── Product Lead (owns vision + prioritization)
├── Tech Lead (owns architecture + hiring)
├── Growth Lead (owns metrics + activation)
└── Operations (finance, hiring, compliance)
```

**Key Difference:** Flatter, cross-functional pods. Engineers talk directly to product & customers.

### 2. Product Lifecycle (The Core Value Cycle)

**Phase 1: Problem Discovery** (3–6 months)
- Interview customers, identify pain points
- Build 10 rapid prototypes
- Kill 9, keep 1 that people use

**Phase 2: MVP Launch** (1–2 months)
- Strip to minimal feature set
- Launch to 100 early users (beta)
- Iterate weekly on feedback

**Phase 3: Product-Market Fit** (3–9 months)
- Retention > 25% weekly DAU
- 10%+ monthly growth (organic)
- Net Promoter Score > 50
- Customers are "pulling" your product

**Phase 4: Scale** (1–3 years)
- Acquire customers profitably (CAC < LTV)
- Automate operations, hire teams
- Expand to adjacent markets

**Why Traditional Business Fails Here:**
- Executives want 12-month plans; tech requires weekly pivots
- Building "complete" product wastes 6 months; MVP wins in 2 weeks
- Perfection kills speed; "shipped" beats "perfect"

### 3. Cloud Economics (The Money Reality)

**Old Model (On-Premise Servers):**
- Buy $500K server today → depreciate over 5 years
- Hire sysadmin ($100K/yr) → fixed cost
- Scale = buy more servers (CapEx)
- Scaling takes 3 months

**New Model (Cloud):**
- Pay $0 upfront
- Pay as you scale: $0–$10K/month as users grow
- Scale in minutes (auto-scaling)
- If product fails, only lost operating costs, not capital

**Implication for Startups:**
- **Unit Economics** = Does revenue per customer exceed cost per customer?
- Burn Rate = Monthly spend ÷ months of runway
- VCs fund burn rate, not revenue (yet)
- Example: $50K/month burn with $1M funding = 20-month runway

### 4. Why Traditional Business Leaders Stumble in Tech

| Dimension | Traditional | Tech |
|-----------|-------------|------|
| **Planning** | 12-month waterfall | 2-week sprints |
| **Decisions** | Consensus meetings | Data + gut (ship fast) |
| **Quality** | Perfect before launch | 70% shipped, 30% iterations |
| **Hiring** | Credentials + experience | Can they ship? Do they learn? |
| **Failure** | Career damage | Expected; learning accelerant |
| **Customer** | Long sales cycles | Direct feedback, viral loops |
| **Org Structure** | Hierarchical silos | Cross-functional pods |

---

## Session Flow (90 minutes)

| Time | Activity |
|------|----------|
| 0–10 min | Icebreaker: "What was your first software product?" |
| 10–25 min | Teaching: Engineering teams & product lifecycle |
| 25–40 min | Teaching: Cloud economics & why tech is different |
| 40–60 min | **Live Python Demo:** Simulate a tech startup's growth |
| 60–80 min | Q&A + Real examples (Airbnb, Stripe, OpenAI journey) |
| 80–90 min | Assign exercise; preview next session |

---

## Python Exercise: "Simulate a Tech Company's MVP Lifecycle"

The student will write Python code that simulates:
1. **MVP Launch** – 100 users, 20% weekly retention
2. **Product Iterations** – Every 2 weeks, improve a metric
3. **Growth Rate** – Track DAU, MoM growth, burn rate
4. **PMF Signal** – When retention crosses 25%, "product-market fit achieved"
5. **Runway Analysis** – How many months until money runs out?

**Key Insight:** This shows why tech companies optimize for velocity + retention, not perfection.

---

## Real-World Examples to Share

1. **Airbnb (2009–2011):** 
   - Launched MVP with hand-picked photos of 50 NYC apartments
   - 2-week iteration cycles
   - After 2 years: Product-market fit in NYC → $20M Series A

2. **Stripe (2010–2012):**
   - Founded because traditional payment processing took 3 months
   - Launched API (MVP) in 6 weeks
   - Iterated on pricing/features weekly
   - Profitability by Year 3

3. **OpenAI GPT-3 (2020–2023):**
   - Launched API (simple beta)
   - User feedback shaped features
   - Iterated from token limits to function-calling
   - ChatGPT went 1M users in 5 days (product-market fit signal)

---

## Discussion Questions

1. **In your BBA program, did you study rapid iteration? Why not?**
   - Expected answer: Traditional business education teaches waterfall, not agile

2. **Why does a startup launch with 20% of a feature set instead of 100%?**
   - Expected answer: Speed to customer feedback matters more than completeness

3. **If a startup burns $50K/month with $500K in the bank, what should they prioritize?**
   - Expected answer: Hit product-market fit signals (retention, growth) before money runs out

4. **How would you explain "product-market fit" to a CFO?**
   - Expected answer: When customers pull your product faster than you can sell it

---

## Resources

**Books:**
- *The Lean Startup* by Eric Ries
- *Zero to One* by Peter Thiel
- *Cracking the PM Interview* by McDowell & Bavaro

**Articles:**
- Y Combinator: "Startup School" (free course, 1 hour overview)
- Paul Graham: "How to Start a Startup" (essay, 15 min read)
- Sequoia: "Capital Allocation" (framework for startup decisions)

**Videos:**
- Airbnb founding story (20 min)
- Stripe launch story (15 min)
- OpenAI CEO on how ChatGPT iterated (30 min)

---

## Deliverable for Next Week

✅ **Complete the Python exercise** (`month-1/session-3/exercises/python_exercise.py`)  
✅ **Submit your output** to `solutions/` folder  
✅ **Explain one insight** in a 1-page memo: "Why does retention matter more than features?"

---

## Preparing for Next Session

**Month 1, Session 4:** Modern Executive Workspace Setup
- We'll configure GitHub, set up AI development environments, and optimize his tools for the 12-month build
- **Homework:** Think about which tools he uses today and what tech debt he wants to eliminate

---

**Session Facilitator Notes:**  
This session bridges traditional business theory and tech reality. The student should leave understanding *why* he needs to unlearn some BBA lessons and embrace experimentation. The Python exercise makes this abstract concept concrete: seeing retention curves, runway, and PMF signals in code builds intuition.
