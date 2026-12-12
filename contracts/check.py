"""Validate plugin metadata and references; never execute skill instructions."""
from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
registry=json.loads((root/'contracts/producers.json').read_text())
json.loads((root/'.claude-plugin/marketplace.json').read_text())
manifest=json.loads((root/'kastra/.claude-plugin/plugin.json').read_text())
assert manifest['license']=='MIT'
assert (root/'kastra/LICENSE').read_text().startswith('MIT License\n'), 'Include the license in the installed plugin'
servers=json.loads((root/'kastra/.mcp.json').read_text())['mcpServers']
assert servers['kastra']['url']=='https://api.kastra.ai/mcp/account'
assert servers['kastra-onboarding']['url']=='https://api.kastra.ai/mcp'
assert len(servers)==2, 'Do not silently duplicate or rename installed namespaces'
released_governance=set(registry['shared_tools'])-set(registry['upcoming_governance_tools'])
assert f"— {len(released_governance)} read-only governance tools" in (root/'README.md').read_text()
known=set(registry['shared_tools']+registry['onboarding_tools']+registry['builder_tools']+registry['upcoming_governance_tools'])
setup = set().union(*registry['consent_tools'].values())
assert len(setup) == 12 and not setup & known
known.update(setup)
skills = root/'kastra/skills'
for name in ['setup', 'policy-builder', 'policy-review', 'gateway-setup']:
 text = (skills/name/'SKILL.md').read_text()
 assert text.startswith(f'---\nname: {name}\ndescription: '), name
 assert f'`/kastra:{name}`' in (root/'README.md').read_text(), name
 assert 'dashboard' in text and 'approve' in text and 'publish' in text, name
builder = (skills/'policy-builder/SKILL.md').read_text()
assert builder.index('`get_policy_setup`') < builder.index('`test_policy_proposal`') < builder.index('`submit_policy_proposal`')
assert '`review_url`' in builder and '`simulation_only`' in builder
readme = (root/'README.md').read_text()
assert re.search(r'`/kastra:setup [^`]*write access for me[^`]*Hold[^`]*`', readme)
for guide in [readme, builder]:
 assert guide.index('`list_gateway_servers`') < guide.index('`list_gateway_tools`')
 assert '`membership_id`' in guide and '`catalog_version`' in guide
review = (skills/'policy-review/SKILL.md').read_text()
assert '`get_policy_publication`' in review and '`withdraw_policy_proposal`' in review and '`review_url`' in review
gateway = (skills/'gateway-setup/SKILL.md').read_text()
assert '`console_url`' in gateway and '`get_gateway_oauth_handoff`' in gateway
for tool in setup:
 assert f'`{tool}`' in (gateway if tool in registry['consent_tools']['gateway_setup'] else builder + review), tool
for file in [root/'README.md',*sorted((root/'kastra/skills').glob('*/SKILL.md'))]:
 text=file.read_text()
 for tool in re.findall(r'`((?:get|list|search|verify|create|compare|kastra_start|kastra_signup|test|submit|withdraw|register|discover|publish|approve)_[a-z_]+)`',text):
  assert tool in known, f'{file}: unknown tool {tool}'
 for cmd in re.findall(r'kastra-edge ([a-z]+(?:-[a-z]+)*)',text):
  assert cmd in registry['edge_commands'],f'{file}: unknown Edge command {cmd}'
assert 'max 200' in (root/'kastra/skills/decision-audit/SKILL.md').read_text()
print('Plugin metadata, namespaces, and public tool/command references passed.')
