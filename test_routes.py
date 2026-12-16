import unittest
from routes import LINKS, route, scenarios


class RouteTest(unittest.TestCase):
    def test_indirect_path(self):
        self.assertEqual(route(LINKS), (6, ("Campus", "CoreA", "CoreB", "Edge", "ISP")))

    def test_every_failure(self):
        self.assertEqual([r[0] if r else None for _, r in scenarios(LINKS)],
                         [6, 8, 6, 8, 6, 9, None])

    def test_reverse(self):
        self.assertEqual(route(LINKS, "ISP", "Campus")[0], 6)

    def test_invalid_cost(self):
        with self.assertRaises(ValueError):
            route([("Campus", "ISP", -1)])
