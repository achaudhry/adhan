import unittest
from praytimes import PrayTimes


class TestPrayTimesInitAndTune(unittest.TestCase):
    def test_constructor_respects_method_argument(self):
        pt = PrayTimes("ISNA")
        self.assertEqual(pt.getMethod(), "ISNA")
        self.assertEqual(pt.getSettings()["fajr"], 15)

        pt2 = PrayTimes("Makkah")
        self.assertEqual(pt2.getMethod(), "Makkah")
        self.assertEqual(pt2.getSettings()["fajr"], 18.5)
        # Ensure instances do not overwrite each other's settings
        self.assertEqual(pt.getSettings()["fajr"], 15)

    def test_tune_updates_offset_without_attribute_error(self):
        pt = PrayTimes("MWL")
        pt.tune({"fajr": 5})
        self.assertEqual(pt.getOffsets()["fajr"], 5)


if __name__ == "__main__":
    unittest.main()
