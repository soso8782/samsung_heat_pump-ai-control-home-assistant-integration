"""The synchronous admin check must wrap HA's synchronous scheduler."""
import ast
from pathlib import Path
import unittest


class SidebarHandlers(unittest.TestCase):
    def test_admin_check_runs_before_scheduling_coroutine(self):
        path = (Path(__file__).resolve().parents[1] / "custom_components"
                / "samsung_heat_pump_ai_control" / "panel.py")
        handlers = {node.name: node for node in ast.parse(path.read_text()).body
                    if isinstance(node, ast.AsyncFunctionDef)}
        for name in ("ws_panel", "ws_history", "ws_action", "ws_sensor_setup", "ws_valves", "ws_vacation"):
            self.assertEqual([ast.unparse(d) for d in handlers[name].decorator_list[-2:]],
                             ["websocket_api.require_admin", "websocket_api.async_response"])


if __name__ == "__main__":
    unittest.main()
