"""
Month 1, Session 3: Student Solution Template
"How Modern Tech & AI Companies Actually Operate"

INSTRUCTIONS FOR STUDENT:
1. Copy this file to: month-1/session-3/exercises/solutions/solution_[your_name].py
2. Modify the simulate_startup() function to adjust parameters OR add new features
3. Answer all reflection questions in the docstring
4. Run your solution and ensure it produces valid output
5. Submit by [DATE]

---
SUBMISSION REQUIREMENTS:
✅ Code runs without errors
✅ Produces valid metrics (retention 0–1, DAU positive)
✅ Answers all 6 reflection questions
✅ One additional insight or modification
---
"""

from month_1.session_3.exercises.python_exercise import StartupSimulator


class ConsoleFormatter:
    """Simple formatter for pretty output."""
    HEADER = '\033[95m'
    OKGREEN = '\033[92m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    
    @staticmethod
    def header(text):
        return f"{ConsoleFormatter.HEADER}{ConsoleFormatter.BOLD}{text}{ConsoleFormatter.ENDC}"
    
    @staticmethod
    def success(text):
        return f"{ConsoleFormatter.OKGREEN}✅ {text}{ConsoleFormatter.ENDC}"


# ============================================================================
# REFLECTION QUESTIONS (ANSWER THESE)
# ============================================================================

REFLECTION_ANSWERS = {
    "question_1": """
    1. COMPARE THE STARTUP TO YOUR COMPANY:
    Your Answer Here:
    - What is your current company's weekly retention? 
    - Do they measure it?
    - If not, how would you convince them to start measuring it?
    """,
    
    "question_2": """
    2. THE PMF BREAKTHROUGH:
    Your Answer Here:
    - Why does the simulation show explosive growth starting at Week 9?
    - Draw the connection between retention crossing 25% and viral loops.
    """,
    
    "question_3": """
    3. BURN RATE PRESSURE:
    Your Answer Here:
    - If your company burns $10K/week with $500K funding, do you:
      a) Build the perfect product over 18 months?
      b) Launch MVP at Week 4 and iterate aggressively?
    - Explain which is correct and why.
    """,
    
    "question_4": """
    4. FEATURE SHIPPING VS. RETENTION:
    Your Answer Here:
    - What if adding "social features" (Week 5) improved engagement by 10%,
      but users who used them left faster?
    - How would a tech company measure this? (Hint: A/B testing)
    """,
    
    "question_5": """
    5. TRADITIONAL BUSINESS BLINDNESS:
    Your Answer Here:
    - Think back to your BBA courses. How much time was spent on retention curves?
    - Why do you think this is?
    - How does this explain why many traditional businesses struggle in tech?
    """,
    
    "question_6": """
    6. YOUR STARTING HYPOTHESIS:
    Your Answer Here:
    - If YOU launched a product tomorrow, what would your Week 1–4 retention look like?
    - Why? (Think about your target user, your competitive advantage, etc.)
    - How could you improve it?
    """,
}


def simulate_startup_custom():
    """
    EXERCISE: Modify the base simulation OR create a new scenario.
    
    Choose one:
    
    OPTION A (Easier): Change simulator parameters
    -----------------------------------------------
    Scenario: You raised $1M (instead of $500K), but burn rate is higher ($20K/week).
    Questions:
    - How does this change your runway?
    - Does your PMF timeline change?
    - What happens if you miss PMF by Week 20?
    
    OPTION B (Medium): Better product, faster retention
    -----------------------------------------------
    Scenario: Your product is better. Week 1 retention is 30% (not 20%).
    Questions:
    - How much faster do you hit PMF?
    - How does this change runway pressure?
    - What does this teach about product quality?
    
    OPTION C (Harder): Multiple scenario comparison
    -----------------------------------------------
    Scenario: Run 3 simulations with different initial retention rates.
    - Slow burn (20% Week 1 retention, same as base)
    - Medium burn (30% Week 1 retention, better onboarding)
    - Fast burn (40% Week 1 retention, amazing product)
    Questions:
    - Which scenario reaches PMF fastest?
    - Which has best chance of surviving on current runway?
    - What does this teach about early product work?
    
    Choose your option and implement below:
    """
    
    print("\n" + "="*100)
    print("CUSTOM STARTUP SIMULATION")
    print("="*100)
    
    # MODIFY THESE PARAMETERS BASED ON YOUR CHOSEN SCENARIO
    initial_users = 100
    burn_rate = 10000  # Try: 15000, 20000
    runway_weeks = 50  # Try: 100, 30
    
    # Create simulator with your parameters
    simulator = StartupSimulator(
        initial_users=initial_users,
        initial_burn_rate=burn_rate,
        runway_weeks=runway_weeks,
    )
    
    # Run simulation
    simulator.run_simulation(num_weeks=24)
    
    # Print results
    simulator.print_report()
    
    # YOUR ANALYSIS HERE:
    print("\n" + "="*100)
    print("MY ANALYSIS")
    print("="*100)
    print("""
    Key Finding #1: [Your insight here]
    
    Key Finding #2: [Your insight here]
    
    Key Finding #3: [Your insight here]
    
    What this teaches me about startups:
    [Your learning here - 2–3 sentences]
    """)
    
    return simulator


def additional_feature():
    """
    BONUS: Implement one new feature to the base simulation.
    
    Ideas:
    - Add "pivoting" logic: If retention is still below 20% at Week 8, pivot product
    - Add "fundraising": Model Series A round when PMF is reached
    - Add "competition": Model market competition slowing your growth
    - Add "pricing changes": Model how price affects retention
    - Add "user cohorts": Track multiple user cohorts with different retention
    
    Choose one and implement it. Describe how it changes the dynamics.
    """
    
    print("\n" + "="*100)
    print("BONUS FEATURE: [Your feature name]")
    print("="*100)
    print("""
    Feature Description:
    [Describe what you added]
    
    How I implemented it:
    [Brief code description]
    
    How it changes the simulation:
    [What new insights does this reveal?]
    """)


def main():
    """Run your complete solution."""
    
    print(ConsoleFormatter.header("MONTH 1, SESSION 3: STUDENT SOLUTION"))
    print("How Modern Tech & AI Companies Actually Operate\n")
    
    # Print reflection questions for reference
    print("="*100)
    print("REFLECTION QUESTIONS (ANSWER IN DOCSTRING)")
    print("="*100)
    for key, question in REFLECTION_ANSWERS.items():
        print(question)
    
    # Run your custom simulation
    simulator = simulate_startup_custom()
    
    # Implement your bonus feature (optional)
    # additional_feature()
    
    print("\n" + ConsoleFormatter.success("Solution complete! Save this file and submit to your coach."))


if __name__ == "__main__":
    main()


"""
SUBMISSION CHECKLIST:

Before submitting, verify:
☐ Code runs without errors
☐ Reflection questions are answered (all 6)
☐ I chose one custom simulation scenario (A, B, or C)
☐ I added one additional insight or modification
☐ Output is saved/exported
☐ File is named: solution_[your_name].py

GRADING CRITERIA:

1. Code Quality (30%)
   - Does it run without errors?
   - Is it well-commented?
   - Does it follow Python conventions?

2. Understanding (40%)
   - Do your reflection answers show deep thinking?
   - Can you connect concepts to real startups?
   - Do you understand retention's importance?

3. Customization (20%)
   - Did you modify/extend the base simulation?
   - Is your scenario realistic?
   - What new insights did you discover?

4. Insight (10%)
   - Did you go beyond the assignment?
   - Is there an "aha!" moment in your analysis?
   - Would this analysis help real founders?

---
Good luck! This is Month 1, Session 3. You're on your journey to becoming a tech-fluent executive.
"""
