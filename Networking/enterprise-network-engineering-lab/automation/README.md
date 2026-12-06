# Automation starter guide

## Setup
```bash
cd enterprise-network-engineering-lab
python3 -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r automation/requirements.txt
```

1. Edit `automation/inventory/devices.yaml` with correct lab IPs, usernames and the SSH/Netmiko device type for your image.
2. Use environment variables for credentials, never commit them: on Linux `export LAB_PASSWORD='...'` and `export LAB_USERNAME='netadmin'`. For stronger hygiene, use secure password prompts or a secrets manager.
3. First run `python automation/python/validate_plan.py` (offline). Then test `ping`/`ssh` from the automation host to every VLAN99 device.
4. Run `python automation/python/render_interfaces.py` to produce *review-only* Jinja-generated text under `automation/generated/`.
5. Run `python automation/python/backup_configs.py` only on your isolated lab. Review output before committing; actual configs may contain secret hashes, keys and community strings and should not be pushed without sanitization. By default backups are saved to gitignored `automation/backups/`.
6. Future: expand to Ansible `cisco.ios.ios_command` with the `network_cli` connection, then validation tests and FortiOS API. NETCONF/RESTCONF should be done on verified compatible platforms (often IOS XE), not assumed on IOL.
