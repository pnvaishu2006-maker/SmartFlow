import unittest
import pandas as pd
from performance_analyzer import analyze_performance


class TestPerformanceAnalyzer(unittest.TestCase):

    def test_invalid_score(self):
        df = pd.DataFrame({
            "Employee": ["Raj"],
            "Score": ["abc"]
        })

        with self.assertRaisesRegex(
            ValueError, "Scores must contain valid numbers"
        ):
            analyze_performance(df, 80)
    def test_valid_performance(self):
        df = pd.DataFrame({
            "Employee": ["Raj", "Priya", "Arun"],
            "Score": [90, 80, 70]
        })

        result = analyze_performance(df, 80)

        self.assertEqual(result[0], 80)
        self.assertEqual(result[1], 90)
        self.assertEqual(result[2], 70)
        self.assertEqual(result[3], "Raj")
        self.assertEqual(len(result[6]), 2)
    def test_score_boundaries(self):
        df = pd.DataFrame({
            "Employee": ["Raj", "Priya"],
            "Score": [0, 100]
        })

        result = analyze_performance(df, 0)

        self.assertEqual(result[0], 50)
        self.assertEqual(result[1], 100)
        self.assertEqual(result[2], 0)
        self.assertEqual(len(result[6]), 2)
    def test_invalid_minimum_score(self):
        df = pd.DataFrame({
            "Employee": ["Raj"],
            "Score": [92]
        })

        for min_score in [-1, 101]:
            with self.subTest(min_score=min_score):
                with self.assertRaisesRegex(
                    ValueError, "Minimum score must be between 0 and 100"
                ):
                    analyze_performance(df, min_score)
    def test_score_categories(self):
        df = pd.DataFrame({
            "Employee": ["Raj", "Priya", "Arun", "Jai"],
            "Score": [90, 80, 70, 69]
        })

        result = analyze_performance(df, 80)
        ranking = result[5]

        self.assertEqual(
            ranking["Category"].tolist(),
            ["Excellent", "Good", "Average", "Needs Improvement"]
        )
    def test_missing_columns(self):
        df = pd.DataFrame({
            "Employee": ["Raj"],
            "Marks": [92]
        })

        with self.assertRaisesRegex(
            ValueError, "Required columns are missing"
        ):
            analyze_performance(df, 80)
    def test_empty_dataset(self):
        df = pd.DataFrame(columns=["Employee", "Score"])

        with self.assertRaisesRegex(
            ValueError, "Performance dataset is empty"
        ):
            analyze_performance(df, 80)
    def test_missing_employee_name(self):
        df = pd.DataFrame({
            "Employee": [None],
            "Score": [92]
        })

        with self.assertRaisesRegex(
            ValueError, "Employee names cannot be missing"
        ):
            analyze_performance(df, 80)
    def test_blank_employee_name(self):
        df = pd.DataFrame({
            "Employee": ["   "],
            "Score": [92]
        })

        with self.assertRaisesRegex(
            ValueError, "Employee names cannot be blank"
        ):
            analyze_performance(df, 80)
    def test_missing_score(self):
        df = pd.DataFrame({
            "Employee": ["Raj"],
            "Score": [None]
        })

        with self.assertRaisesRegex(
            ValueError, "Scores cannot be empty"
        ):
            analyze_performance(df, 80)
    def test_score_out_of_range(self):
        df = pd.DataFrame({
            "Employee": ["Raj"],
            "Score": [105]
        })
        with self.assertRaises(ValueError):
            analyze_performance(df, 80)
    def test_negative_score(self):
        df = pd.DataFrame({
            "Employee": ["Raj"],
            "Score": [-5]
        })
        with self.assertRaises(ValueError):
            analyze_performance(df, 80)
    def test_category_boundaries(self):
        df = pd.DataFrame({
            "Employee": ["A", "B", "C", "D"],
            "Score": [69, 70, 80, 90]
            
        })
        result = analyze_performance(df, 80)
        ranking = result[5]
        categories = ranking.set_index("Employee")["Category"]
        self.assertEqual(categories["A"], "Needs Improvement")
        self.assertEqual(categories["B"], "Average")
        self.assertEqual(categories["C"], "Good")
        self.assertEqual(categories["D"], "Excellent")
    def test_minimum_score_filter(self):
        df = pd.DataFrame({
            "Employee": ["Raj", "Priya", "Arun"],
            "Score": [90, 80, 70]
        })
        result = analyze_performance(df, 80)
        filtered = result[6]
        self.assertEqual(len(filtered), 2)
        self.assertEqual(
            filtered["Employee"].tolist(),
            ["Raj", "Priya"]
        )
    def test_top_two_employees(self):
        df = pd.DataFrame({
            "Employee": ["Raj", "Priya", "Arun"],
            "Score": [75, 95, 85]
        })
        result = analyze_performance(df, 80)
        top_two = result[11]
        self.assertEqual(len(top_two), 2)
        self.assertEqual(
            top_two["Employee"].tolist(),
            ["Priya", "Arun"]
        )

if __name__ == "__main__":
    unittest.main()