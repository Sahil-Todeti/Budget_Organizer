#!/usr/bin/env python3
"""
Smart Budget Organizer App (CLI)
"""

from dataclasses import dataclass


WELCOME_MESSAGE = "Hey, welcome to your budget friendly app made with AI"
PROVIDERS = ["Gmail", "X", "Yahoo", "AppleID"]


@dataclass
class BudgetProfile:
    linked_provider: str
    personal_income: float
    family_income: float
    months_to_save: int
    savings_goal: float
    spend_preference: str


def ask_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", "")
        try:
            value = float(raw)
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def ask_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if value <= 0:
                print("Please enter a value greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def link_account() -> str:
    print("\nPlease link your app with one account:")
    for idx, provider in enumerate(PROVIDERS, start=1):
        print(f"{idx}. {provider}")

    while True:
        choice = input("Choose an option (1-4): ").strip()
        if choice in {"1", "2", "3", "4"}:
            return PROVIDERS[int(choice) - 1]
        print("Invalid option. Enter 1, 2, 3, or 4.")


def ask_spending_preference() -> str:
    print("\nWhat do you want to do right now?")
    print("1. Save more for the future")
    print("2. Spend on travel or another purchase")
    while True:
        choice = input("Choose 1 or 2: ").strip()
        if choice == "1":
            return "save"
        if choice == "2":
            return "spend"
        print("Invalid option. Enter 1 or 2.")


def savings_advice(profile: BudgetProfile) -> str:
    monthly_target = profile.savings_goal / profile.months_to_save
    monthly_income_pool = (profile.personal_income + profile.family_income) / 12
    savings_ratio = (monthly_target / monthly_income_pool) * 100 if monthly_income_pool > 0 else 0

    lines = [
        "\n--- Smart Saving Plan ---",
        f"Goal amount: ${profile.savings_goal:,.2f}",
        f"Timeline: {profile.months_to_save} month(s)",
        f"Monthly savings target: ${monthly_target:,.2f}",
        f"Estimated monthly income pool: ${monthly_income_pool:,.2f}",
        f"Target savings ratio: {savings_ratio:.1f}% of monthly income",
    ]

    if savings_ratio <= 20:
        lines.append("Plan quality: Strong and realistic.")
    elif savings_ratio <= 35:
        lines.append("Plan quality: Possible, but requires tighter budgeting.")
    else:
        lines.append("Plan quality: Aggressive. Consider extending your timeline or lowering the goal.")

    lines.extend(
        [
            "\nRecommended actions:",
            "1. Use a 50/30/20 baseline (needs/wants/savings) and increase savings category first.",
            "2. Automate transfers right after payday to avoid overspending.",
            "3. Cut 2 recurring costs (subscriptions, food delivery, impulse shopping).",
            "4. Send windfalls (bonuses/tax refund/gifts) directly to your goal fund.",
        ]
    )

    return "\n".join(lines)


def spending_advice(profile: BudgetProfile) -> str:
    total_income = profile.personal_income + profile.family_income
    suggested_annual_fun_budget = total_income * 0.08
    suggested_monthly_fun_budget = suggested_annual_fun_budget / 12

    budget_tier = "low"
    if suggested_monthly_fun_budget >= 500:
        budget_tier = "medium"
    if suggested_monthly_fun_budget >= 1200:
        budget_tier = "high"

    travel_options = {
        "low": [
            "Local road trip (2-3 days) with budget hotels/hostels",
            "Nearby national or state park trip",
            "Off-season city break with train/bus deals",
        ],
        "medium": [
            "Domestic flight + 4-5 day trip booked 6-8 weeks early",
            "All-inclusive short vacation with deal alerts",
            "Regional international trip during shoulder season",
        ],
        "high": [
            "Longer international trip with early-bird booking",
            "Multi-city domestic trip with reward points",
            "Premium stay while keeping daily spend capped",
        ],
    }

    lines = [
        "\n--- Smart Spending Plan ---",
        f"Suggested annual fun budget (8% of income): ${suggested_annual_fun_budget:,.2f}",
        f"Suggested monthly spend cap: ${suggested_monthly_fun_budget:,.2f}",
        "\nReasonable travel ideas for your budget:",
    ]
    for item in travel_options[budget_tier]:
        lines.append(f"- {item}")

    lines.extend(
        [
            "\nIf you choose a non-travel purchase:",
            "1. Wait 48 hours before buying (avoid impulse purchases).",
            "2. Compare 3 stores/apps and set a strict max price.",
            "3. Buy used/refurbished when possible.",
            "4. Keep at least 3 months of essentials untouched as emergency reserves.",
        ]
    )

    return "\n".join(lines)


def main() -> None:
    print(WELCOME_MESSAGE)
    linked_provider = link_account()
    print(f"Linked successfully with: {linked_provider}")

    print("\nLet's understand your budget profile.")
    personal_income = ask_float("Enter your annual income ($): ")
    family_income = ask_float("Enter your total family annual income ($): ")
    months_to_save = ask_int("How many months do you want to save for? ")
    savings_goal = ask_float("How much money do you want to save in total ($)? ")
    spend_preference = ask_spending_preference()

    profile = BudgetProfile(
        linked_provider=linked_provider,
        personal_income=personal_income,
        family_income=family_income,
        months_to_save=months_to_save,
        savings_goal=savings_goal,
        spend_preference=spend_preference,
    )

    if profile.spend_preference == "save":
        print(savings_advice(profile))
    else:
        print(spending_advice(profile))

    print("\nThanks for using your smart budget organizer app.")


if __name__ == "__main__":
    main()
