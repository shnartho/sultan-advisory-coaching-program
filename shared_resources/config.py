# Shared Configuration & Utilities for 12-Month Program

"""
Common functions, constants, and utilities used across all Python exercises.
Import these to maintain consistency across the program.
"""

import os
from datetime import datetime

# ============================================================================
# PROGRAM CONSTANTS
# ============================================================================

PROGRAM_NAME = "12-Month AI Executive Coaching Program"
PROGRAM_VERSION = "1.0"
PROGRAM_START = datetime(2026, 12, 1)
PROGRAM_END = datetime(2027, 12, 31)

# Key metrics thresholds (Tech industry standards)
PMF_RETENTION_THRESHOLD = 0.25  # 25% weekly retention = Product-Market Fit signal
VIRAL_COEFFICIENT = 0.3  # Viral loop starts when users refer others at 30%+ rate
MIN_ENGAGEMENT_ACTIVE = 0.30  # 30%+ engagement = "active user"
TARGET_MOM_GROWTH = 0.10  # 10% month-over-month growth (post-PMF)

# Financial metrics
DEFAULT_BURN_RATE = 10000  # $/week (typical early-stage startup)
DEFAULT_RUNWAY_WEEKS = 50  # Typical Series A funding

# Platform URLs & accounts (populate during Month 1, Session 4)
GITHUB_USERNAME = "[To be filled]"
GITHUB_REPOSITORY = "https://github.com/[username]/ai-executive-coaching"
NOTION_WORKSPACE = "[To be filled]"
MAKE_ACCOUNT = "[To be filled]"
ZAPIER_ACCOUNT = "[To be filled]"
LINKEDIN_PROFILE = "[To be filled]"

# ============================================================================
# LOGGING & OUTPUT HELPERS
# ============================================================================

class ConsoleFormatter:
    """Pretty-print outputs for exercises."""
    
    # ANSI color codes
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    
    @staticmethod
    def header(text):
        return f"{ConsoleFormatter.HEADER}{ConsoleFormatter.BOLD}{text}{ConsoleFormatter.ENDC}"
    
    @staticmethod
    def success(text):
        return f"{ConsoleFormatter.OKGREEN}✅ {text}{ConsoleFormatter.ENDC}"
    
    @staticmethod
    def warning(text):
        return f"{ConsoleFormatter.WARNING}⚠️  {text}{ConsoleFormatter.ENDC}"
    
    @staticmethod
    def error(text):
        return f"{ConsoleFormatter.FAIL}❌ {text}{ConsoleFormatter.ENDC}"
    
    @staticmethod
    def info(text):
        return f"{ConsoleFormatter.OKBLUE}ℹ️  {text}{ConsoleFormatter.ENDC}"
    
    @staticmethod
    def metric(label, value, unit=""):
        return f"   • {label}: {value} {unit}"


# ============================================================================
# DATA STRUCTURES & HELPERS
# ============================================================================

class StartupMetrics:
    """Standard startup metrics used across modules."""
    
    def __init__(self):
        self.dau = 0  # Daily Active Users
        self.mau = 0  # Monthly Active Users
        self.retention_rate = 0.0  # Weekly retention (0.0–1.0)
        self.engagement_level = 0.0  # % of active users taking key action
        self.churn_rate = 0.0  # 1 - retention_rate
        self.viral_coefficient = 0.0  # How many new users per existing user
        self.ltv = 0.0  # Lifetime Value (USD)
        self.cac = 0.0  # Customer Acquisition Cost (USD)
        self.payback_period = 0  # Weeks to recover CAC via LTV
    
    def calculate_mau(self):
        """Rough estimate: MAU ≈ DAU * 2.5 (varies by product type)."""
        return int(self.dau * 2.5)
    
    def pmf_signal(self):
        """Returns True if product-market fit criteria are met."""
        return (
            self.retention_rate >= PMF_RETENTION_THRESHOLD and
            self.viral_coefficient > 0.2 and
            self.ltv > self.cac
        )
    
    def __repr__(self):
        return (
            f"StartupMetrics(DAU={self.dau}, Retention={self.retention_rate:.1%}, "
            f"Engagement={self.engagement_level:.1%}, Viral={self.viral_coefficient:.2f})"
        )


class BusinessCase:
    """Model for capstone business case (Month 6)."""
    
    def __init__(self, project_name, description):
        self.project_name = project_name
        self.description = description
        self.build_cost = 0  # $ to build
        self.build_time = 0  # Weeks
        self.annual_revenue_impact = 0  # $ saved or generated per year
        self.annual_cost_savings = 0  # $ operations savings per year
        self.user_base = 0  # Number of users (internal or external)
    
    def roi(self):
        """Return on Investment = (Annual Impact - Annual Cost) / Build Cost."""
        annual_impact = self.annual_revenue_impact + self.annual_cost_savings
        if self.build_cost == 0:
            return 0
        return (annual_impact - self.build_cost) / self.build_cost
    
    def payback_months(self):
        """Months to recover build cost."""
        annual_impact = self.annual_revenue_impact + self.annual_cost_savings
        monthly_impact = annual_impact / 12
        if monthly_impact == 0:
            return float('inf')
        return self.build_cost / monthly_impact
    
    def __repr__(self):
        return (
            f"{self.project_name}: "
            f"Build ${self.build_cost/1000:.0f}K → "
            f"Annual Impact ${(self.annual_revenue_impact + self.annual_cost_savings)/1000:.0f}K → "
            f"ROI {self.roi():.0%}"
        )


# ============================================================================
# FILE I/O HELPERS
# ============================================================================

def save_exercise_output(filename, content):
    """Save exercise output to file (for portfolio later)."""
    os.makedirs("outputs", exist_ok=True)
    filepath = os.path.join("outputs", filename)
    with open(filepath, "w") as f:
        f.write(content)
    print(ConsoleFormatter.success(f"Output saved to {filepath}"))


def load_dataset(dataset_name):
    """Load a dataset from shared_resources/datasets/."""
    path = f"../../shared_resources/datasets/{dataset_name}.csv"
    if not os.path.exists(path):
        print(ConsoleFormatter.error(f"Dataset not found: {dataset_name}"))
        return None
    # In later months, we'll load with pandas
    return path


# ============================================================================
# VALIDATION HELPERS
# ============================================================================

def validate_retention_curve(retention_values):
    """Check if retention curve is realistic (should mostly decrease over time)."""
    if not retention_values:
        return False
    
    # Retention should not spike unexpectedly
    for i in range(1, len(retention_values)):
        if retention_values[i] - retention_values[i-1] > 0.15:  # > 15% improvement
            return False
    return True


def validate_financial_model(monthly_revenue, monthly_costs, runway_months):
    """Validate basic financial assumptions."""
    if monthly_revenue < 0 or monthly_costs < 0:
        return False, "Revenue and costs must be non-negative"
    if runway_months <= 0:
        return False, "Runway must be positive"
    return True, "Financial model valid"


# ============================================================================
# TEMPLATE RESPONSES (For coach feedback)
# ============================================================================

FEEDBACK_TEMPLATES = {
    "excellent": "🌟 Excellent work! You demonstrated deep understanding of [TOPIC]. Your analysis shows you're ready for the next level.",
    "good": "✅ Good submission. You got the core concept. Next time, consider [SUGGESTION] to deepen your insight.",
    "needs_work": "⚠️ This is a good start, but let's iterate. Try [SUGGESTION] and resubmit.",
    "exceptional": "🚀 This is exceptional. You've gone beyond the assignment. This is capstone-quality work.",
}


# ============================================================================
# QUICK REFERENCE: TECH DEFINITIONS
# ============================================================================

TECH_DEFINITIONS = {
    "DAU": "Daily Active Users - users who took a key action today",
    "MAU": "Monthly Active Users - users who took a key action this month",
    "Retention": "% of users who return in the next time period (weekly/monthly)",
    "Churn": "1 - Retention; % of users who don't come back",
    "PMF": "Product-Market Fit - when users want your product as much as you want to build it (25%+ retention)",
    "LTV": "Lifetime Value - total revenue a customer generates over their lifetime",
    "CAC": "Customer Acquisition Cost - $ spent to acquire one customer",
    "Viral Coefficient": "How many new users each existing user brings (1.0 = slow; 1.5+ = viral)",
    "Burn Rate": "$ spent per month (early-stage startups have negative cash flow)",
    "Runway": "Months until funding runs out at current burn rate",
    "MVP": "Minimum Viable Product - smallest version that proves the core idea",
    "A/B Testing": "Split users randomly: Group A gets version 1, Group B gets version 2, measure which wins",
    "Pivot": "Change product strategy when retention/growth plateaus",
    "TAM": "Total Addressable Market - $ size of the entire market you're targeting",
    "ARR": "Annual Recurring Revenue - revenue from subscriptions (key metric for SaaS)",
    "NPS": "Net Promoter Score - measure of customer satisfaction (0–100)",
}


# ============================================================================
# EXERCISE REGISTRATION (For coach tracking)
# ============================================================================

EXERCISES = {
    "month_1_session_3": {
        "title": "Simulate a Tech Startup's MVP Lifecycle",
        "file": "month-1/session-3/exercises/python_exercise.py",
        "concepts": ["Retention curves", "Product-Market Fit", "Burn rate", "Runway", "Growth dynamics"],
        "deliverable": "Startup simulation output + reflection memo",
    },
    # More exercises will be added as the program progresses
}


if __name__ == "__main__":
    print(ConsoleFormatter.header(f"{PROGRAM_NAME} - Configuration & Utilities"))
    print(f"Version: {PROGRAM_VERSION}")
    print(f"Program Duration: {PROGRAM_START.date()} to {PROGRAM_END.date()}")
    print(f"\nKey Thresholds:")
    print(ConsoleFormatter.metric("PMF Retention", f"{PMF_RETENTION_THRESHOLD:.0%}"))
    print(ConsoleFormatter.metric("Target Monthly Growth", f"{TARGET_MOM_GROWTH:.0%}"))
    print(ConsoleFormatter.metric("Default Burn Rate", f"${DEFAULT_BURN_RATE:,.0f}", "/week"))
    print("\nUse: from config import ConsoleFormatter, StartupMetrics, BusinessCase")
