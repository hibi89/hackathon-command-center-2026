"""Opt-in, create-only private repositories. Never modify an existing repository."""
import argparse
import json
import os
from pathlib import Path
import sys
import from_push
from provision import GitHub, OWNER, NAME, REQ_ID, SHA, ProvisionError

PREFIX = 'requests/private_repos/'
APPROVAL = 'owner-requested-create-private-only'


def validate_private(r, path):
    if not isinstance(r, dict) or set(r) != {'schema_version','owner','name','request_id','visibility','approval'}:
        raise ProvisionError('invalid private request keys')
    if type(r['schema_version']) is not int or r['schema_version'] != 1 or r['owner'] != OWNER:
        raise ProvisionError('invalid schema or owner')
    if r['visibility'] != 'private' or r['approval'] != APPROVAL:
        raise ProvisionError('private creation approval required')
    rid, name = r['request_id'], r['name']
    if not isinstance(rid, str) or not REQ_ID.fullmatch(rid) or path != PREFIX + rid + '.json':
        raise ProvisionError('request path mismatch')
    if not isinstance(name, str) or not NAME.fullmatch(name) or name.lower().endswith('.git'):
        raise ProvisionError('invalid name')
    return r


def create_private(client, r):
    validate_private(r, PREFIX + str(r.get('request_id')) + '.json')
    full = OWNER + '/' + r['name']
    route = '/repos/' + full
    if client.api('GET', route)[0] != 404:
        raise ProvisionError('existing or inaccessible target, no changes')
    status, created = client.api('POST', '/user/repos', {
        'name': r['name'], 'private': True, 'auto_init': True})
    def verified(obj):
        return (isinstance(obj, dict) and obj.get('full_name') == full and
                obj.get('private') is True and obj.get('visibility') == 'private' and
                type(obj.get('id')) is int and obj['id'] > 0)
    if status != 201 or not verified(created):
        raise ProvisionError('creation response unverified, stop')
    status, actual = client.api('GET', route)
    if status != 200 or not verified(actual) or actual['id'] != created['id']:
        raise ProvisionError('readback unverified, stop')
    print('PRIVATE_CREATED_AND_VERIFIED')


def main():
    if sys.argv[1:] == ['--from-push']:
        from_push.PREFIX = PREFIX
        path = from_push.get_new_request(os.environ['GITHUB_BEFORE'], os.environ['GITHUB_SHA'], os.environ['GITHUB_ACTOR'])
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as out:
            print('request=' + path, file=out)
        return
    p = argparse.ArgumentParser()
    p.add_argument('--request', required=True)
    p.add_argument('--policy-sha', required=True)
    p.add_argument('--execute', action='store_true')
    p.add_argument('--confirm')
    a = p.parse_args()
    path = Path(a.request)
    if not SHA.fullmatch(a.policy_sha) or not path.is_file() or path.is_symlink():
        raise ProvisionError('invalid policy SHA or file')
    r = validate_private(json.loads(path.read_text(encoding='utf-8')), a.request)
    if not a.execute:
        print('PRIVATE_DRY_RUN_OK')
        return
    if a.confirm != r['request_id'] or os.getenv('HAECHONG_PROVISIONER_ENABLE') != 'YES_CREATE_PRIVATE_REPO':
        raise ProvisionError('private activation and confirmation required')
    create_private(GitHub(os.getenv('GH_REPO_PROVISIONER_TOKEN')), r)


if __name__ == '__main__':
    try:
        main()
    except (KeyError, ValueError, ProvisionError, OSError) as e:
        sys.exit('PRIVATE_REQUEST_STOPPED: ' + str(e))
