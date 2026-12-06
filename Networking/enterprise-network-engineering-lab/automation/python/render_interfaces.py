from pathlib import Path
import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
base = Path(__file__).resolve().parents[1]
config = yaml.safe_load((base / 'inventory/devices.yaml').read_text())
env = Environment(loader=FileSystemLoader(str(base / 'templates')), undefined=StrictUndefined,
                  trim_blocks=True, lstrip_blocks=True)
result = env.get_template('vlans.j2').render(vlans=config['vlans'])
out = base / 'generated' / 'vlans-preview.txt'
out.parent.mkdir(exist_ok=True)
out.write_text(result)
print(f'Rendered for review only: {out}')
