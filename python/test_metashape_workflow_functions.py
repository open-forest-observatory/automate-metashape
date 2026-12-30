import unittest
from types import SimpleNamespace
from unittest.mock import patch

import yaml


class TestConvertObjects(unittest.TestCase):
    def test_mixed_list_preserves_values_and_order(self):
        ground = object()
        metashape = SimpleNamespace(
            Vector=object, PointClass=SimpleNamespace(Ground=ground)
        )
        with patch.dict("sys.modules", Metashape=metashape):
            from metashape_workflow_functions import convert_objects

            cfg = yaml.safe_load("""
                export:
                  classes: [2, Metashape.PointClass.Ground, other, null, false]
                project:
                  photo_path: [/data/Metashape/images, Metashape.jpg]
                """)
            original = cfg["export"]["classes"]
            convert_objects(cfg)

        self.assertEqual(cfg["export"]["classes"], [2, ground, "other", None, False])
        self.assertEqual(original[1], "Metashape.PointClass.Ground")
        self.assertEqual(
            cfg["project"]["photo_path"], ["/data/Metashape/images", "Metashape.jpg"]
        )
