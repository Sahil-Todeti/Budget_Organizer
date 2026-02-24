import unittest

from app import BudgetProfile, WELCOME_MESSAGE, savings_advice, spending_advice


def _sample_profile(spend_preference: str = "save") -> BudgetProfile:
    return BudgetProfile(
        linked_provider="Gmail",
        personal_income=60000,
        family_income=90000,
        months_to_save=12,
        savings_goal=12000,
        spend_preference=spend_preference,
    )


class TestBudgetApp(unittest.TestCase):
    def test_welcome_message_exact(self) -> None:
        self.assertEqual(
            WELCOME_MESSAGE,
            "Hey, welcome to your budget friendly app made with AI",
        )

    def test_savings_advice_contains_core_sections(self) -> None:
        text = savings_advice(_sample_profile("save"))
        self.assertIn("Smart Saving Plan", text)
        self.assertIn("Monthly savings target", text)
        self.assertIn("Recommended actions", text)

    def test_spending_advice_contains_travel_and_purchase_tips(self) -> None:
        text = spending_advice(_sample_profile("spend"))
        self.assertIn("Smart Spending Plan", text)
        self.assertIn("Reasonable travel ideas", text)
        self.assertIn("non-travel purchase", text)


if __name__ == "__main__":
    unittest.main()
