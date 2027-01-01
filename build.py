"""Check connector sources and package host-specific review ZIPs offline."""
import argparse, io, ipaddress, json, zipfile
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
P = 'plugins/obsdog/'
NAME = 'obsdog'
SKILLS = ['find', 'remember', 'maintain', 'documentify']

def read_files():
    paths = ['metadata.json', 'docs/setup.md', 'docs/guide.md', 'evals/cases.json',
             '.agents/plugins/marketplace.json', '.claude-plugin/marketplace.json',
             '.cursor-plugin/marketplace.json', P+'plugin.json',
             P+'.claude-plugin/plugin.json', P+'.cursor-plugin/plugin.json']
    paths.extend(P+'skills/'+skill+'/SKILL.md' for skill in SKILLS)
    files = {key:(ROOT/key).read_text(encoding='utf8') for key in paths}
    files[P+'assets/icon.png'] = (ROOT/P/'assets/icon.png').read_bytes()
    return files

def check(files):
    if not __debug__:
        raise RuntimeError('Run Python without -O to enable package checks')
    meta=json.loads(files['metadata.json'])
    assert meta['slug']==NAME and meta['displayName']=='ObsDog'
    icon=files[meta['logo']]
    assert icon.startswith(b'\x89PNG\r\n\x1a\n')
    assert icon[16:24]==bytes.fromhex('0000020000000200')
    guide=files['docs/guide.md'].split('## 한국어')[0].strip()
    for skill in SKILLS:
        assert files[P+'skills/'+skill+'/SKILL.md'].strip().endswith(guide)
    cases=json.loads(files['evals/cases.json'])
    assert len(set(item['id'] for item in cases))==len(cases)==17
    assert sum(c['context']=='implicit' for c in cases)==3
    for key, data in files.items():
        if key.endswith('marketplace.json'):
            entry=json.loads(data)['plugins'][0]
            src=entry['source']
            assert entry['name']==NAME
            assert (src if isinstance(src,str) else src['path']).removeprefix('./')==P.rstrip('/')
        if key.endswith('plugin.json'):
            plugin=json.loads(data)
            assert plugin['description']==meta['description']
            ui=plugin['extensions']['com.openai']['interface'] if 'extensions' in plugin else plugin
            assert ui.get('icon',ui.get('logo'))=='./assets/icon.png'

def packages(files):
    outputs={}
    for host,manifest in [('chatgpt','plugin.json'),('claude','.claude-plugin/plugin.json'),('grok','.cursor-plugin/plugin.json')]:
        buffer=io.BytesIO()
        with zipfile.ZipFile(buffer,'w',zipfile.ZIP_DEFLATED) as z:
            for path,data in files.items():
                if path.startswith(P+'skills/') or path in (P+manifest, P+'assets/icon.png'):
                    z.writestr(path[len(P):],data)
        with zipfile.ZipFile(buffer) as z:
            assert z.testzip() is None and len(z.namelist())==6
            assert json.loads(z.read(manifest))['name']==NAME
            for key in SKILLS:
                assert ('name: '+key+'\n') in z.read('skills/'+key+'/SKILL.md').decode()
        outputs[host+'.zip']=buffer.getvalue()
    return outputs

def endpoint(url):
    u=urlsplit(url)
    if (u.scheme!='https' or not u.hostname or u.username is not None or u.query or u.fragment
        or any(c.isspace() or c in '\\<>"' for c in url) or u.hostname=='localhost'):
        raise ValueError('Use the operator-issued HTTPS URL without credentials or query.')
    if u.port is not None and not u.port: raise ValueError('Invalid port')
    try: ip=ipaddress.ip_address(u.hostname)
    except ValueError: pass
    else:
        if not ip.is_global: raise ValueError('Use a public host')
    return {'mcpServers':{'obsdog':{'type':'http','url':url}}}

def openai_candidate(archive, url, authorize, token, client_id, issuer=None, output_format="agent"):
    if output_format not in ("agent", "codex"):
        raise ValueError("Unsupported OpenAI package format")
    """Add only public registration metadata to a separate review artifact."""
    for address in (url, authorize, token):
        endpoint(address)
    if not client_id or any(c.isspace() for c in client_id):
        raise ValueError('Use the registered public client ID')
    auth = {'type': 'oauth', 'authorizationUrl': authorize, 'tokenUrl': token,
            'resource': url, 'baseScopes': ['knowledge:read'], 'defaultScopes': [],
            'client': {'mode': 'provided', 'clientId': client_id, 'tokenEndpointAuthMethod': 'none'}}
    if issuer is not None:
        endpoint(issuer)
        auth['authorizationServerBase'] = issuer
    config = {'$schema': 'https://agent-plugins.org/schemas/1.0.0/mcp.schema.json',
              'mcpServers': {NAME: {'type': 'streamable-http', 'url': url,
                                    'extensions': {'com.openai': {'auth': auth}}}}}
    details = json.loads((ROOT/'evals/openai-review.json').read_text(encoding='utf8'))
    cases = details['review']['test_cases']
    if len(cases['positive']) != 5 or len(cases['negative']) != 3:
        raise ValueError('Expected five positive and three negative cases')
    buf = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(archive)) as src, zipfile.ZipFile(
            buf, 'w', zipfile.ZIP_DEFLATED) as z:
        if 'mcp.json' in src.namelist():
            raise ValueError('MCP already configured')
        manifest = json.loads(src.read('plugin.json'))
        ext = manifest['extensions']['com.openai']
        ext['review'] = details['review']
        ext['publication'] = details['publication']
        for name in src.namelist():
            if name != 'plugin.json':
                z.writestr(name, src.read(name))
        manifest_name = 'plugin.json'
        config_name = 'mcp.json'
        if output_format == 'codex':
            manifest_name = '.codex-plugin/plugin.json'
            config_name = '.mcp.json'
            interface = ext.pop('interface')
            interface['capabilities'] = ['Search notes', 'Read notes', 'Record authorized decisions and corrections']
            manifest.update(homepage=interface['websiteURL'], interface=interface, skills='./skills/', mcpServers='./.mcp.json')
            config.pop('$schema')
            config['mcpServers'][NAME].pop('type')
        z.writestr(manifest_name, json.dumps(manifest, indent=2, ensure_ascii=False))
        z.writestr(config_name, json.dumps(config, indent=2))
    with zipfile.ZipFile(buf) as z:
        assert z.testzip() is None and json.loads(z.read(config_name)) == config
    return buf.getvalue()


def main():
    a=argparse.ArgumentParser()
    group=a.add_mutually_exclusive_group(required=True)
    group.add_argument('--check', action='store_true')
    group.add_argument('--out', type=Path)
    a.add_argument('--url')
    a.add_argument('--openai-format', choices=('agent','codex'), default='agent')
    a.add_argument('--openai-issuer', help='Exact OAuth issuer from public authorization-server metadata')
    a.add_argument('--openai', nargs=3, metavar=('AUTHORIZE_URL','TOKEN_URL','PUBLIC_CLIENT_ID'))
    opts=a.parse_args()
    if opts.openai_issuer and not opts.openai: a.error('--openai-issuer requires --openai')
    if opts.openai and not opts.url: a.error('--openai requires --url and --out')
    if opts.url and not opts.out: a.error('--url requires --out')
    cfg=endpoint(opts.url) if opts.url else None
    files=read_files()
    check(files)
    bundles=packages(files)
    if opts.openai:
        bundles['obsdog-openai-candidate.zip']=openai_candidate(
            bundles['chatgpt.zip'], opts.url, *opts.openai, issuer=opts.openai_issuer, output_format=opts.openai_format)
    if opts.out:
        opts.out.mkdir(parents=True,exist_ok=False)
        for key,data in bundles.items():
            (opts.out/key).write_bytes(data)
        if cfg:
            (opts.out/'.mcp.json').write_text(json.dumps(cfg,indent=2),encoding='utf8')
            (opts.out/'connect.md').write_text('ChatGPT and Grok Bot remote URL\n\n'+opts.url+'\n\n'+files['docs/setup.md'],encoding='utf8')
    print('OK: 3 catalogs, 3 base ZIPs with icon and 4 skills each, 17 evaluation cases')

if __name__=='__main__':
    main()
