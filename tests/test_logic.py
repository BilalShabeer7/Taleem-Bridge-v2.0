import unittest
from datetime import date

from taleembridge_logic import (
    PATHWAY_RULES,
    VERIFIED_CENTRES,
    assess_goal,
    centre_verification_age,
    filter_centres,
    generate_first_year_plan,
    pakistan_whatsapp_number,
    phone_to_tel,
)


class TaleemBridgeLogicTests(unittest.TestCase):
    def test_pathway_keys_are_available(self):
        self.assertEqual(set(PATHWAY_RULES), {"none", "primary", "middle", "matric"})

    def test_matric_goal_for_middle_is_supported(self):
        result = assess_goal({"last_grade": "middle", "goal": "matric"})
        self.assertTrue(result["actionable"])
        self.assertEqual(result["status"], "supported")

    def test_job_goal_does_not_invent_a_pathway(self):
        result = assess_goal({"last_grade": "middle", "goal": "job"})
        self.assertFalse(result["actionable"])
        self.assertEqual(result["status"], "needs_facilitator")

    def test_vocational_goal_uses_only_the_supplied_guidance(self):
        result = assess_goal({"last_grade": "primary", "goal": "vocational"})
        self.assertEqual(result["status"], "partial")
        self.assertFalse(result["actionable"])
        self.assertIn("مخصوص کورس", result["message"])

    def test_one_year_plan_does_not_promise_matric_after_primary(self):
        plan = generate_first_year_plan(
            {"last_grade": "primary", "goal": "matric", "study_time": "3-6"}
        )
        self.assertIn("12–18 ماہ", plan)
        self.assertIn("پہلے سال", plan)
        self.assertIn("ضمانت", plan)

    def test_centre_filter_is_city_specific(self):
        self.assertEqual(len(filter_centres("rawalpindi")), 1)
        self.assertEqual(len(filter_centres("islamabad")), 1)
        self.assertEqual(filter_centres("other"), [])

    def test_phone_helpers(self):
        self.assertEqual(phone_to_tel("0333-5106401"), "03335106401")
        self.assertEqual(pakistan_whatsapp_number("0332-0361611"), "923320361611")

    def test_verification_age(self):
        centre = VERIFIED_CENTRES[0]
        self.assertEqual(centre_verification_age(centre, date(2026, 12, 17)), 16)


if __name__ == "__main__":
    unittest.main()
