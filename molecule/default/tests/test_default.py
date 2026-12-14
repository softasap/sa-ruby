import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_chruby_installed(host):
    assert host.file('/usr/local/bin/chruby-exec').exists


def test_ruby_install_installed(host):
    assert host.file('/usr/local/bin/ruby-install').exists


def test_ruby_compiled(host):
    f = host.file('/opt/rubies/ruby-3.4.13/bin/ruby')
    assert f.exists
    assert host.run('/opt/rubies/ruby-3.4.13/bin/ruby -v').stdout.strip() != ''


# NOTE: testinfra tests run via `pytest` against the molecule inventory.
# They require the paramiko package (in pyproject.toml) and resolvable
# SSH targets — prefer the ansible verifier (verify.yml) which runs
# inside the molecule inventory context.
