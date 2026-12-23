import unittest
from unittest.mock import Mock
from private_repo import validate_private, create_private, ProvisionError, APPROVAL, PREFIX

r = dict(schema_version=1, owner='hibi89', request_id='example-01', visibility='private',
         name='Demo', approval=APPROVAL)
path = PREFIX + 'example-01.json'
repo = dict(id=123, full_name='hibi89/Demo', private=True, visibility='private')


class PrivateTests(unittest.TestCase):
    def test_reject(self):
        for k,v in [('owner','other'),('approval',''),('visibility','public'),('name','../x'),
                    ('request_id','wrong'),('schema_version',True),('extra','key')]:
            with self.assertRaises(ProvisionError):
                validate_private(dict(r, **{k:v}), path)

    def test_create(self):
        c = Mock()
        c.api.side_effect = [(404,None),(201,repo),(200,repo)]
        create_private(c,r)
        self.assertEqual(c.api.call_count,3)
        self.assertEqual(c.api.call_args_list[1].args,('POST','/user/repos',dict(name='Demo',private=True,auto_init=True)))

    def test_existing(self):
        c = Mock()
        c.api.return_value = (200,repo)
        self.assertRaises(ProvisionError,create_private,c,r)
        self.assertEqual(c.api.call_count,1)

    def test_mismatch(self):
        for bad in [dict(repo,private=False),dict(repo,visibility='public'),dict(repo,id=456),dict(repo,full_name='other/Demo')]:
            c = Mock()
            c.api.side_effect = [(404,None),(201,repo),(200,bad)]
            self.assertRaises(ProvisionError,create_private,c,r)
            self.assertEqual(c.api.call_count,3)
