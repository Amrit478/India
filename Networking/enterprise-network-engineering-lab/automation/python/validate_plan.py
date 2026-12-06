from pathlib import Path
import ipaddress
import yaml

base = Path(__file__).resolve().parents[1]
data = yaml.safe_load((base / 'inventory/devices.yaml').read_text())
networks = [ipaddress.ip_network(v['network']) for v in data['vlans']]
assert len({v['id'] for v in data['vlans']}) == len(networks), 'Duplicate VLAN IDs'
for idx, network in enumerate(networks):
    for other in networks[idx+1:]:
        assert not network.overlaps(other), f'Overlapping: {network} / {other}'
for d in data['devices']:
    ipaddress.ip_address(d['host'])
print(f'OK: {len(networks)} VLANs with no overlap and {len(data["devices"])} device addresses valid')
