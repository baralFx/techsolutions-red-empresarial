"""Contrasta las copias IOS con las transcripciones reales de la reapertura."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
MLS = (ROOT / 'configuraciones/MLS.txt').read_text(encoding='utf-8-sig')

class Entrega(unittest.TestCase):
    def test_svi_y_relay(self):
        for vlan in (10, 20, 30, 40):
            with self.subTest(vlan=vlan):
                svi = MLS.split(f'\ninterface Vlan{vlan}\n')[1].split('exit')[0]
                self.assertIn(f'ip address 192.168.{vlan}.1 255.255.255.0', svi)
                self.assertIn('no shutdown', svi)
                helpers = [s for s in svi.splitlines() if s.startswith('ip helper-address')]
                self.assertEqual(helpers, [] if vlan == 30 else ['ip helper-address 192.168.30.20'])

    def test_ospf(self):
        ospf = MLS.split('router ospf 1\n')[1].split('exit')[0]
        self.assertIn('network 10.0.0.0 0.0.0.3 area 0', ospf)
        for vlan in (10, 20, 30, 40):
            self.assertIn(f'network 192.168.{vlan}.0 0.0.0.255 area 0', ospf)
            self.assertIn(f'passive-interface Vlan{vlan}', ospf)

    def test_rrhh(self):
        port = MLS.split('interface FastEthernet0/4\n')[1].split('exit')[0]
        self.assertIn('switchport mode access', port)
        self.assertIn('switchport access vlan 40', port)

    def test_transcripciones(self):
        for i, destino in enumerate((20, 40, 10, 30)):
            with self.subTest(pc=i):
                texto = (ROOT / f'evidencias/reapertura/PC{i}.txt').read_text(encoding='utf8')
                self.assertIn(f'192.168.{10*(i+1)}.100', texto.split('>ping ')[0])
                pruebas = texto.split('>ping ')[1:]
                self.assertEqual(len(pruebas), 5)
                for prueba, ip in zip(pruebas, ['30.10','30.20','30.10','30.20',f'{destino}.100']):
                    self.assertIn('Ping statistics for 192.168.' + ip + ':', prueba)
                    self.assertGreater(int(re.search(r'Received = (\d+)', prueba)[1]), 0)
                self.assertTrue(pruebas[2].startswith('empresa.local'))
                self.assertTrue(pruebas[3].startswith('dhcp.local'))

if __name__ == '__main__':
    unittest.main()
