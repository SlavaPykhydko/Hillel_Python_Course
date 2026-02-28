import unittest
import math
from unittest.mock import patch, Mock
from lesson_09.homework_09_2 import Sphere, calculate_volume_and_log_old, SimpleLogger, calculate_volume_and_log, logger


class TestSphere(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        print("begin")

    @classmethod
    def tearDownClass(cls):
        print("end")

    def test_sphere_positive_values(self):
        test_cases = [
            (1, 4/3 * math.pi * 1**3),
            (2.2, 4/3 * math.pi * 2.2**3),
            (0.5, 4/3 * math.pi * 0.5**3),
            (9, 4 / 3 * math.pi * 9**3)
        ]
        for radius, expected_volume in test_cases:
            with self.subTest(radius=radius):
                sphere = Sphere(radius=radius)
                actual_volume = sphere.volume()
                self.assertAlmostEqual(actual_volume, expected_volume, places=3)

    def test_sphere_negative_values_for_valueError(self):
        for radius in [-1, 0, -10]:
            with self.subTest(radius=radius):
                with self.assertRaises(ValueError) as context:
                    Sphere(radius=radius)
                # self.assertEqual(str(context.exception), "Radius must be positive")
                self.assertIn("positive", str(context.exception))

    def test_sphere_negative_values_for_TypeError(self):
        for radius in ['a', ' ', '$']:
            with self.subTest(radius=radius):
                with self.assertRaises(TypeError) as context:
                    Sphere(radius=radius)
                self.assertIn("number", str(context.exception))


    def test_calculate_and_log(self):
        sphere = Sphere(radius=2)
        logger_old = SimpleLogger()
        expected_volume = calculate_volume_and_log_old(sphere, logger_old)
        expected_message = f'Object: {sphere}, volume is: {sphere.volume()}'

        self.assertEqual(logger_old.last_message, expected_message)
        self.assertEqual(expected_volume, sphere.volume())

        # mock_obj = Mock()
        # mock_obj.volume.return_value = 50
        # mock_obj.__repr__ = Mock(return_value="Sphere(radius=2)")
        #
        # mock_logger = Mock()
        #
        # result = calculate_volume_and_log(mock_obj, mock_logger)
        #
        # self.assertEqual(result, 50)
        # mock_obj.volume.assert_called_once()
        # mock_logger.log.assert_called_once_with(
        #     "Object: Sphere(radius=2), volume is: 50"
        # )

    def test_log_for_sphere(self):
        with self.assertLogs(logger=logger, level='DEBUG') as cm:
            sphere = Sphere(radius=2)
            expected_message = f'Object: {sphere}, volume is: {sphere.volume()}'
            expected_volume = calculate_volume_and_log(sphere, logger)

        # for el in cm.records:
        #     print(el)
        # print(len(cm.records))
        self.assertEqual(len(cm.records), 5)
        self.assertIn(expected_message, cm.output[4])
        self.assertIn("For volume calculation, it was used formula (4/3) * math.pi * radius**3 ", cm.output[3])
        self.assertIn("All conditions were met. Sphere with radius 2 was created.", cm.output[0])
        self.assertIn("just for testing secret word secret=", cm.output[1])

        # self.assertEqual(4, len(cm.records))

if __name__ == "__main__":
    unittest.main(verbosity=2)