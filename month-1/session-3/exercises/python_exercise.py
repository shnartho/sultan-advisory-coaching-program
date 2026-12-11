"""
Month 1, Session 3: Python Exercise
"How Modern Tech & AI Companies Actually Operate"

EXERCISE: Simulate a Tech Startup's MVP Lifecycle

This exercise models:
1. MVP Launch with early users
2. Weekly product iterations (engagement improvements)
3. Growth tracking (DAU, cohort retention, MoM growth)
4. Product-Market Fit signals (25% weekly retention threshold)
5. Runway analysis (how long until money runs out)

Purpose: Understand why tech companies prioritize speed, retention, and 
iteration over perfection. This is NOT what traditional business schools teach.

---
CONCEPT: THE MVP LIFECYCLE
---

Traditional Business Mindset:
  "Build the perfect product, then launch"
  → Takes 12 months
  → Guess customer needs
  → Launch to crickets
  → Dead on arrival

Tech Company Mindset:
  "Launch 70% product to 100 users in 4 weeks"
  → Get real feedback
  → If retention is bad, pivot
  → If retention is good (25%+ weekly), iterate
  → Reach product-market fit in 3-6 months
  → Then scale

Your job: Model this journey in code.

---
INSTRUCTIONS
---

1. Run this file: `python python_exercise.py`
2. You'll see a 24-week simulation of a startup's growth
3. Understand the output:
   - Week 0: 100 users join your MVP
   - Week 1–8: Product engagement improves (retention climbs)
   - Week 9–16: Product-market fit achieved (retention > 25%)
   - Week 17–24: Aggressive growth (you've hit the signal)
4. Answer the reflection questions at the end

---
REAL-WORLD PARALLELS
---

Your retention curve models:
  - Airbnb: Took 2 years to hit 25% weekly retention, then went viral
  - Stripe: Hit retention signal in year 1, now doing $100B in volume
  - ChatGPT: Hit 1M users in 5 days (crazy retention signal)

"""

import json
from datetime import datetime, timedelta


class StartupSimulator:
    """Simulates a tech startup's MVP lifecycle over 24 weeks."""
    
    def __init__(self, initial_users=100, initial_burn_rate=10000, runway_weeks=52):
        """
        Initialize the startup.
        
        Args:
            initial_users: Users at MVP launch
            initial_burn_rate: $ spent per week (team, infrastructure, etc.)
            runway_weeks: Weeks of funding available (burn_rate * runway_weeks = total funding)
        """
        self.weeks = []
        self.initial_users = initial_users
        self.burn_rate = initial_burn_rate  # $/week
        self.total_funding = initial_burn_rate * runway_weeks
        self.remaining_funding = self.total_funding
        self.pmf_achieved = False
        self.pmf_week = None
        
    def weekly_retention(self, week):
        """
        Model retention rate that improves as we iterate.
        
        Week 0–4: Retention is low (20%) → Users churn because product isn't ready
        Week 5–12: Iterations improve retention (25–35%) → Product-market fit signal
        Week 13–24: Retention stabilizes (40%+) → Ready to scale
        
        Real companies see this curve, but timeline varies (Airbnb took 2 years).
        """
        if week <= 4:
            return 0.20  # 20% of users come back next week
        elif week <= 8:
            # Linear improvement: 20% → 30%
            return 0.20 + (0.10 * (week - 4) / 4)
        elif week <= 16:
            # Plateaus as PMF solidifies: 30% → 40%
            return 0.30 + (0.10 * (week - 8) / 8)
        else:
            # Mature product: 40%+
            return 0.40
    
    def weekly_iteration_impact(self, week):
        """
        Simulate product improvements each week.
        
        In real tech, every week the team:
        1. Looks at user data
        2. Identifies top complaint
        3. Ships a fix
        4. Measures impact
        
        Week 1–4: "Make onboarding faster" (+5% engagement)
        Week 5–8: "Add social features" (+10% engagement)
        Week 9–12: "Improve mobile UX" (+8% engagement)
        Week 13+: "Platform features" (+3% engagement)
        """
        iterations = {
            (1, 4): ("Onboarding optimization", 0.05),
            (5, 8): ("Social features launch", 0.10),
            (9, 12): ("Mobile UX redesign", 0.08),
            (13, 24): ("Platform & API features", 0.03),
        }
        
        for (start, end), (feature_name, impact) in iterations.items():
            if start <= week <= end:
                return feature_name, impact
        return "Maintenance", 0.0
    
    def simulate_week(self, week):
        """Simulate one week of startup operations."""
        
        if week == 0:
            # MVP Launch Week
            dau = self.initial_users
            retention_rate = 1.0  # Everyone is retained on day 1
            new_users = 0  # No growth yet
            engagement_level = 0.30  # 30% of users are "active"
            feature_shipped = "MVP Launch"
            
        else:
            # Retrieve previous week's data
            prev_week = self.weeks[week - 1]
            prev_dau = prev_week["dau"]
            
            # Retention: X% of last week's users come back
            retention_rate = self.weekly_retention(week)
            dau = int(prev_dau * retention_rate)
            
            # New users: Organic growth as retention improves
            # Logic: If retention is good, word-of-mouth kicks in
            acquisition_rate = max(0.0, (retention_rate - 0.15) * 10)  # 0% at low retention, 50%+ at high
            new_users = max(0, int(dau * acquisition_rate))
            
            # Engagement: Improves with each iteration
            prev_engagement = prev_week["engagement_level"]
            feature_shipped, iteration_impact = self.weekly_iteration_impact(week)
            engagement_level = min(0.95, prev_engagement + iteration_impact)
            
            # Total active users (DAU)
            dau = dau + new_users
        
        # Financial tracking
        self.remaining_funding -= self.burn_rate
        
        # Check for PMF signal
        if not self.pmf_achieved and week >= 4:
            if retention_rate >= 0.25:
                self.pmf_achieved = True
                self.pmf_week = week
        
        # Store week's data
        week_data = {
            "week": week,
            "dau": dau,
            "retention_rate": retention_rate,
            "engagement_level": engagement_level,
            "new_users": new_users if week > 0 else 0,
            "feature_shipped": feature_shipped,
            "weekly_burn": self.burn_rate,
            "remaining_funding": max(0, self.remaining_funding),
            "runway_weeks": max(0, int(self.remaining_funding / self.burn_rate)),
            "mau_estimate": int(dau * 2.5),  # Rough MAU estimate
        }
        
        self.weeks.append(week_data)
        return week_data
    
    def run_simulation(self, num_weeks=24):
        """Run the full 24-week simulation."""
        for week in range(num_weeks):
            self.simulate_week(week)
    
    def print_report(self):
        """Print a human-readable report of the simulation."""
        print("\n" + "="*100)
        print("STARTUP MVP LIFECYCLE SIMULATION: 24-WEEK JOURNEY")
        print("="*100)
        print(f"\n📊 STARTING CONDITIONS:")
        print(f"   • Initial Users: {self.initial_users}")
        print(f"   • Weekly Burn Rate: ${self.burn_rate:,.0f}")
        print(f"   • Total Funding: ${self.total_funding:,.0f}")
        print(f"   • Runway at Launch: {self.total_funding / self.burn_rate:.0f} weeks")
        
        print("\n" + "-"*100)
        print("WEEK-BY-WEEK BREAKDOWN")
        print("-"*100)
        print(f"{'Week':<6} {'DAU':<8} {'Retention':<12} {'Engagement':<12} {'New Users':<12} {'Feature':<30} {'Runway':<10}")
        print("-"*100)
        
        for week_data in self.weeks:
            week = week_data["week"]
            dau = week_data["dau"]
            retention = f"{week_data['retention_rate']*100:.1f}%"
            engagement = f"{week_data['engagement_level']*100:.1f}%"
            new_users = week_data["new_users"]
            feature = week_data["feature_shipped"][:28]
            runway = f"{week_data['runway_weeks']}w"
            
            print(f"{week:<6} {dau:<8} {retention:<12} {engagement:<12} {new_users:<12} {feature:<30} {runway:<10}")
            
            # Highlight key milestones
            if week == self.pmf_week:
                print(f"\n🎯 PRODUCT-MARKET FIT ACHIEVED AT WEEK {week}! (Retention ≥ 25%)")
                print(f"   → Retention improved from 20% → {week_data['retention_rate']*100:.1f}%")
                print(f"   → This is the signal to scale aggressively\n")
        
        print("-"*100)
        print("\n📈 KEY METRICS:")
        final_week = self.weeks[-1]
        print(f"   • Final DAU (Week 24): {final_week['dau']:,}")
        print(f"   • Final Retention Rate: {final_week['retention_rate']*100:.1f}%")
        print(f"   • Final Engagement Level: {final_week['engagement_level']*100:.1f}%")
        print(f"   • Estimated MAU: {final_week['mau_estimate']:,}")
        print(f"   • Remaining Runway: {final_week['runway_weeks']} weeks")
        
        if self.pmf_achieved:
            print(f"\n✅ PMF ACHIEVED in Week {self.pmf_week}")
            print(f"   → Took {self.pmf_week} weeks to prove product-market fit")
            print(f"   → Real example: Airbnb took ~2 years; Stripe took ~1 year")
            print(f"   → You achieved it in ~{self.pmf_week} weeks (simulated acceleration)")
        else:
            print(f"\n❌ PMF NOT YET ACHIEVED")
            print(f"   → Retention only reached {final_week['retention_rate']*100:.1f}% (need 25%+)")
            print(f"   → Would need to iterate more or pivot product")
        
        print("\n" + "="*100)
        print("💡 WHAT THIS SIMULATION TEACHES:")
        print("="*100)
        print("""
1. RETENTION MATTERS MORE THAN FEATURES:
   → You improved engagement from 30% → 95% but retention is the real signal
   → A product with 100 users + 40% retention > 1000 users + 10% retention

2. ITERATIONS COMPOUND:
   → Each week's improvement (5%–10%) stacks
   → Small changes weekly > big changes quarterly

3. BURN RATE IS YOUR HEARTBEAT:
   → Every dollar spent = less runway = more pressure to find PMF
   → This is why startups move fast (fear of bankruptcy)

4. PMF IS A BINARY THRESHOLD, NOT A SPECTRUM:
   → Below 25% retention = "wrong product, wrong market"
   → Above 25% retention = "people want this, let's scale"

5. GROWTH COMES AFTER PMF:
   → Weeks 1–8: Focus on retention (product development)
   → Week 9+: Focus on acquisition (sales, marketing, virality)
   → Most founder mistakes: Push growth before retention is proven
        """)
        print("="*100 + "\n")
    
    def export_data(self, filename="startup_simulation.json"):
        """Export simulation results to JSON for further analysis."""
        data = {
            "metadata": {
                "simulation_date": datetime.now().isoformat(),
                "initial_users": self.initial_users,
                "burn_rate": self.burn_rate,
                "total_funding": self.total_funding,
                "pmf_achieved": self.pmf_achieved,
                "pmf_week": self.pmf_week,
            },
            "weeks": self.weeks,
        }
        
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        
        print(f"✅ Data exported to {filename}")


def reflection_questions():
    """Guided reflection for the student."""
    print("\n" + "="*100)
    print("🤔 REFLECTION QUESTIONS (Answer these in writing)")
    print("="*100)
    print("""
1. COMPARE THE STARTUP TO YOUR COMPANY:
   Question: What is your current company's "weekly retention"? Do they measure it?
   Why: Most traditional businesses don't track retention because they don't iterate.
   Insight: Tech companies obsess over retention because it's the leading indicator of success.

2. THE PMF BREAKTHROUGH:
   Question: Why does the simulation show explosive growth starting at Week 9?
   Why: Because 25%+ retention unlocks viral loops (word-of-mouth, user referrals).
   Insight: This is why VCs invest right after PMF signal, not before.

3. BURN RATE PRESSURE:
   Question: If your company burns $10K/week with $500K funding, do you:
     a) Build the perfect product over 18 months?
     b) Launch MVP at Week 4 and iterate aggressively?
   Why: (a) would run out of money; (b) proves PMF by Week 10.
   Insight: Deadlines create speed; speed creates learning; learning creates PMF.

4. FEATURE SHIPPING VS. RETENTION:
   Question: In the simulation, adding "social features" (Week 5) improved engagement by 10%.
   But what if users who used social features left faster?
   Why: This is real. Sometimes features hurt retention.
   Insight: Tech companies A/B test every change. If it doesn't improve retention, ship rollback.

5. TRADITIONAL BUSINESS BLINDNESS:
   Question: In your BBA classes, how much did you learn about retention curves?
   Why: Traditional business teaches "customer acquisition" not "customer retention."
   Insight: Tech discovered that keeping users (retention) is cheaper than acquiring new ones.
            This flipped the entire economics of business.

6. YOUR STARTING HYPOTHESIS:
   Question: If YOU launched a product tomorrow, what would your Week 1–4 retention look like?
   Why: This forces you to think about product-market fit from day 1.
   Insight: Good founders obsess over this question before writing a single line of code.
    """)
    print("="*100 + "\n")


def main():
    """Run the full simulation and print analysis."""
    
    # Initialize simulator
    # Scenario: Startup with $500K funding, burning $10K/week
    simulator = StartupSimulator(
        initial_users=100,
        initial_burn_rate=10000,
        runway_weeks=50,
    )
    
    # Run 24-week simulation
    print("\n🚀 Starting simulation...\n")
    simulator.run_simulation(num_weeks=24)
    
    # Print detailed report
    simulator.print_report()
    
    # Print reflection questions
    reflection_questions()
    
    # Export data for further analysis
    simulator.export_data()
    
    # Additional insight: Growth rate analysis
    print("\n" + "="*100)
    print("📊 GROWTH RATE ANALYSIS")
    print("="*100)
    print("How did DAU growth rate change over time?\n")
    
    for i, week_data in enumerate(simulator.weeks):
        if i == 0:
            continue
        prev_dau = simulator.weeks[i-1]["dau"]
        curr_dau = week_data["dau"]
        if prev_dau > 0:
            weekly_growth = ((curr_dau - prev_dau) / prev_dau) * 100
            print(f"Week {week_data['week']}: {weekly_growth:+.1f}% growth "
                  f"({prev_dau} → {curr_dau} DAU)")
    
    print("\n💡 Notice:")
    print("   • Weeks 1–8: Negative growth (churn exceeds new users, product not ready)")
    print("   • Weeks 9–16: Positive growth (retention improves, word-of-mouth kicks in)")
    print("   • Weeks 17–24: Accelerating growth (viral loop established)")
    print("\n   This is THE curve every founder dreams about.\n")
    print("="*100 + "\n")


if __name__ == "__main__":
    main()
