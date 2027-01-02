import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_code_server_installed(host):
    binary = host.file('/opt/code_server/bin/code-server')

    assert binary.exists
    assert binary.user == 'root'
    assert oct(binary.mode) == '0o755'


def test_code_server_service_layout(host):
    assert host.file('/etc/systemd/system/code-server.service').exists
    env = host.file('/opt/code_server/env')

    assert env.exists
    assert env.user == 'root'
    assert env.mode == 0o600
