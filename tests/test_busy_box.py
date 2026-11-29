# qbdisplay – Tests: Hinweis "Drucker beschäftigt", warme Box (QIDI-Grenze), Box-Trennungen
#
# Copyright (C) 2026  STRE
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version. See <https://www.gnu.org/licenses/>.

import copy
import unittest

from tests import helpers  # noqa: F401


class CbRpc(object):
    """Merkt sich die Rückrufe, damit der Test die Antwort von Klipper selbst auslöst."""

    def __init__(self):
        self.sent = []
        self.last_cb = None

    def call(self, method, params=None, cb=None):
        self.sent.append((params or {}).get('script', method))
        self.last_cb = cb

    def gcode(self, script, cb=None):
        self.call('printer.gcode.script', {'script': script}, cb)


class BusyTest(unittest.TestCase):
    def setUp(self):
        from tools import scenarios
        from qbdisplay.canvas import ListSink
        self.t = scenarios.NOW
        self.app = scenarios.make_app(ListSink())
        self.app.clock = lambda: self.t
        self.rpc = self.app.rpc = CbRpc()

    def toast(self):
        return self.app._toast[0] if self.app._toast else ''

    def test_light_sent_once_while_waiting(self):
        self.app.toggle_light()
        self.app.toggle_light()
        self.app.toggle_light()
        self.assertEqual(len(self.rpc.sent), 1)
        self.assertIn('Wartet noch', self.toast())
        self.rpc.last_cb(None, None)          # Klipper hat ausgeführt
        self.app.toggle_light()
        self.assertEqual(len(self.rpc.sent), 2)

    def test_busy_hint_after_delay(self):
        self.app.toggle_light()
        self.app._toast = None
        self.t += 1
        self.app.tick()
        self.assertIsNone(self.app._toast)
        self.t += 3
        self.app.tick()
        self.assertIn('beschäftigt', self.toast())
        self.app._toast = None
        self.t += 2
        self.app.tick()
        self.assertIsNone(self.app._toast)     # nur einmal
        self.rpc.last_cb(None, None)
        self.assertIn('Ausgeführt', self.toast())

    def test_fast_answer_no_hint(self):
        self.app.toggle_light()
        self.rpc.last_cb(None, None)
        self.app._toast = None
        self.t += 10
        self.app.tick()
        self.assertIsNone(self.app._toast)
        self.assertEqual(self.app._quick, {})

    def test_error_clears_wait(self):
        self.app.toggle_light()
        self.rpc.last_cb(None, 'Verbindung getrennt')
        self.app.toggle_light()
        self.assertEqual(len(self.rpc.sent), 2)

    def test_babystep_not_deduplicated(self):
        self.app.gcode('SET_GCODE_OFFSET Z_ADJUST=0.02 MOVE=1', quick=True)
        self.app.gcode('SET_GCODE_OFFSET Z_ADJUST=0.02 MOVE=1', quick=True)
        self.assertEqual(len(self.rpc.sent), 2)

    def test_box_commands_unchanged(self):
        self.app.gcode('E_LOAD SLOT=0')
        self.app.gcode('E_LOAD SLOT=0')
        self.assertEqual(len(self.rpc.sent), 2)
        self.assertEqual(self.app._quick, {})


class WarmBoxQidiLimitTest(unittest.TestCase):
    def setUp(self):
        from tools import scenarios
        from qbdisplay.canvas import ListSink
        self.app = scenarios.make_app(ListSink())
        self.app.gcode = lambda *a, **k: None
        self.app.st.update({'mmu': {'gate_status': [1, 1, 0, 0], 'gate': -1, 'filament_pos': 0,
                                    'action': 'Idle', 'gate_material': ['PLA', 'PETG', '', ''],
                                    'gate_filament_name': ['', '', '', ''],
                                    'gate_box_max': [0, 45, None, None]},
                           'hall_filament_width_sensor': {'Diameter': -0.2}})
        self.temp(22.0)

    def temp(self, t):
        self.app.st.update({'temperature_sensor unit0_Env': {'temperature': t},
                            'heater_generic unit0_heater': {'temperature': t, 'target': 0.0}})
        self.app._status_changed()
        self.app._cache.clear()

    def test_petg_below_limit_ok(self):
        self.temp(44.0)
        self.assertIsNone(self.app.warm_box(1))

    def test_petg_above_limit_warns(self):
        self.temp(48.0)
        w = self.app.warm_box(1)
        self.assertIn('48', w)
        self.assertIn('45', w)
        self.app.load_slot(1)
        self.assertIsNotNone(self.app.dialog)

    def test_pla_still_warns_from_35(self):
        self.temp(38.0)
        self.assertIsNotNone(self.app.warm_box(0))
        self.assertIsNone(self.app.warm_box(1))


class BoxDropTest(unittest.TestCase):
    def setUp(self):
        from tools import scenarios
        from qbdisplay.canvas import ListSink
        self.t = scenarios.NOW
        self.app = scenarios.make_app(ListSink())
        self.app.clock = lambda: self.t
        box = scenarios._qidi_box(2, [('PLA', 'PLA', '#151515'), ('PETG', 'PETG', '#1714B0')])
        off = scenarios._qidi_box(0, [], online=0)
        scenarios._qidi_status(self.app, [box, off, off, off], '')
        self.boxes = self.app.st.get('box_extras', 'boxes')
        self.assertEqual(self.app.box_units, [0])
        self.app._toast = None

    def online(self, on, t=0):
        self.t += t
        boxes = copy.deepcopy(self.boxes)
        boxes[0]['is_online'] = 1 if on else 0
        self.app.st.update({'box_extras': {'boxes': boxes}})
        self.app._status_changed()

    def toast(self):
        return self.app._toast[0] if self.app._toast else ''

    def test_single_drop_toast(self):
        self.online(False, 5)
        self.assertIn('Box 1 getrennt', self.toast())
        self.assertIsNone(self.app.dialog)
        self.online(True, 5)
        self.assertIn('wieder verbunden', self.toast())

    def test_repeated_drops_explain(self):
        self.online(False, 5)
        self.online(True, 5)
        self.online(False, 60)
        self.assertIsNotNone(self.app.dialog)
        self.assertIn('Wackelkontakt', self.app.dialog.text)
        self.assertIn('2-mal', self.app.dialog.text)

    def test_drops_far_apart_no_dialog(self):
        self.online(False, 5)
        self.online(True, 5)
        self.online(False, 20 * 60)
        self.assertIsNone(self.app.dialog)

    def test_klipper_restart_not_counted(self):
        for _i in range(2):
            self.app.st.update({'webhooks': {'state': 'startup'}})
            self.online(False, 5)
            self.app.st.update({'webhooks': {'state': 'ready'}})
            self.online(True, 5)
        self.assertIsNone(self.app.dialog)
        self.assertEqual(self.app._box_drops, {})

    def test_status_messages_without_change_quiet(self):
        for _i in range(5):
            self.online(True, 1)
        self.assertIsNone(self.app._toast)


if __name__ == '__main__':
    unittest.main()
