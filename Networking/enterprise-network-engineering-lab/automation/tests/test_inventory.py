import ipaddress
from pathlib import Path
import yaml

def test_vlan_networks_do_not_overlap():
    p=Path(__file__).resolve().parents[1]/'inventory/devices.yaml'
    inventory=yaml.safe_load(p.read_text())
    nets=[ipaddress.ip_network(x['network']) for x in inventory['vlans']]
    assert all(not a.overlaps(b) for i,a in enumerate(nets) for b in nets[i+1:])
