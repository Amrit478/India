"""Lab-only backups. Private outputs are gitignored. Requires SSH and LAB_PASSWORD."""
from pathlib import Path
import os
import getpass
import yaml
from netmiko import ConnectHandler

base=Path(__file__).resolve().parents[1]
devices=yaml.safe_load((base/'inventory/devices.yaml').read_text())['devices']
username=os.getenv('LAB_USERNAME','netadmin')
password=os.getenv('LAB_PASSWORD') or getpass.getpass('Lab device password: ')
out=base/'backups'
out.mkdir(exist_ok=True)
for dev in devices:
    print(f"Backing up {dev['name']} ({dev['host']})")
    try:
        with ConnectHandler(device_type=dev['device_type'], host=dev['host'],
                            username=username, password=password) as conn:
            text=conn.send_command('show running-config', read_timeout=45)
        (out/f"{dev['name']}.cfg").write_text(text)
    except Exception as exc:
        print(f"FAILED {dev['name']}: {exc}")
print('Done. Backups are PRIVATE and ignored by Git; sanitize before publication.')
