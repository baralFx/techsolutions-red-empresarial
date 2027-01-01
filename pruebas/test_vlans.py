"""Comprueba las copias IOS de la fase 2 sin acceder al simulador."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

def bloques(equipo):
    texto = (ROOT / 'configuraciones' / (equipo + '.txt')).read_text(encoding='utf-8-sig')
    partes = {}
    actual = None
    for linea in texto.splitlines():
        linea = linea.strip().lower()
        if re.match(r'^(interface |vlan [0-9])', linea):
            actual = linea
            partes.setdefault(actual, [])
        elif linea in ('exit', 'end', '!'):
            actual = None
        elif actual and linea:
            partes[actual].append(linea)
    return partes

class Segmentacion(unittest.TestCase):
    def test_vlan(self):
        for equipo in ('MLS', 'SW1'):
            for vlan, nombre in [(10,'admin'), (20,'ventas'), (30,'servicios')]:
                with self.subTest(equipo=equipo, vlan=vlan):
                    self.assertIn('name '+nombre, bloques(equipo)[f'vlan {vlan}'])

    def test_accesos(self):
        for equipo, vlans in [('MLS',[10,20]), ('SW1',[30,30,30])]:
            for puerto,vlan in enumerate(vlans,1):
                with self.subTest(equipo=equipo, puerto=puerto):
                    lineas = bloques(equipo)[f'interface fastethernet0/{puerto}']
                    self.assertEqual([x for x in lineas if x.startswith('switchport ')],
                                     ['switchport mode access', f'switchport access vlan {vlan}'])
                    self.assertIn('no shutdown',lineas)
                    self.assertNotIn('shutdown',lineas)

    def test_trunk(self):
        for equipo in ('MLS','SW1'):
            with self.subTest(equipo=equipo):
                lineas = bloques(equipo)['interface fastethernet0/24']
                self.assertEqual([x for x in lineas if x.startswith('switchport mode')],
                                 ['switchport mode trunk'])
                self.assertEqual([x for x in lineas if x.startswith('switchport trunk allowed')],
                                 ['switchport trunk allowed vlan 10,20,30'])
                self.assertIn('no shutdown',lineas)
                self.assertNotIn('shutdown',lineas)
                if equipo == 'MLS':
                    self.assertIn('switchport trunk encapsulation dot1q',lineas)

if __name__ == '__main__':
    unittest.main(verbosity=2)
