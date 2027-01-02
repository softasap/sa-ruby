# sa-ruby

[![Build Status](https://github.com/softasap/sa-ruby/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-ruby/actions?query=workflow%3ACI)

Ansible role that provisions a source-built ruby stack:

* [chruby](https://github.com/postmodern/chruby) — ruby switcher
* [ruby-install](https://github.com/postmodern/ruby-install) — ruby builder
* ruby **3.4.13** compiled into `/opt/rubies` (configurable)
* optional nginx + [phusion passenger](https://www.phusionpassenger.com/) (Debian family)
* optional sample rails application (best effort, co-applied with
  [sa-postgres](https://galaxy.ansible.com/softasap/sa_postgres))

## Supported platforms

| Family  | Releases verified (molecule matrix)         |
|---------|---------------------------------------------|
| Ubuntu  | 22.04 (jammy), 24.04 (noble)                |
| Debian  | 12 (bookworm), 13 (trixie)                  |
| EL      | 9 (rocky) — ruby toolchain only*            |
| Alpine  | 3.19 — ruby toolchain only                  |

\* EL9 is a claimed platform (meta/main.yml) and converged green in the
molecule matrix, but the `generic/rocky9` box kills its sshd ~30 min after
fresh creation on some hosts, so it is commented out of the default
scenario by default — re-enable it in `molecule/default/molecule.yml`
to test EL9 manually.

nginx + passenger is Debian-family only (passenger upstream publishes no
nginx module RPM for EL).

## Role variables

```yaml
# toolchain
chruby_version: "0.3.9"
ruby_install_version: "0.10.2"
ruby_version: "3.4.13"
rubies_location: /opt/rubies

# compile an extra system ruby into /usr/local (second full build).
# off by default: passenger_ruby points at /opt/rubies directly.
option_ruby_install_setsystem: false

# nginx + passenger block (Debian family only)
option_install_nginx_passenger: true

# sample rails app checkout (best effort, legacy rails-devise stub)
option_install_sampleapp: false
```

Build dependencies are selected automatically per package family and can be
extended by overriding `build_packages_debian`, `build_packages_redhat` or
`build_packages_alpine`.

Sample application variables (used when `option_install_sampleapp: true`):

```yaml
app_short_name: app
app_env: production
app_domain: domain.local
app_repository: https://github.com/RailsApps/rails-devise.git
app_base_dir: /var/www
app_www_root: "{{ app_base_dir }}/public"

app_db_host: localhost
app_db_user: app_user
app_db_password: app_password
app_db_name: app_database

app_dependencies:
  - libsqlite3-dev
  - libmysqlclient-dev
  - libpq-dev
  - git
  - nodejs
  - npm
```

## Example playbook

Minimal (ruby toolchain + nginx/passenger):

```yaml
- hosts: www
  become: true

  pre_tasks:
    - debug: msg="Pre tasks section"

  roles:
    - role: "sa-ruby"
      ruby_version: "3.4.13"
      option_install_sampleapp: false
      option_install_nginx_passenger: true
```

Full stack with sample rails app on postgres (companion role from
Ansible Galaxy provides the database, `option_create_app_user` creates
`app_user`/`app_database` matching the sample app defaults):

```yaml
- hosts: www
  become: true

  pre_tasks:
    - debug: msg="Pre tasks section"

  roles:
    - role: "softasap.sa_postgres"
      postgresql_version: "16"
      option_create_app_user: true
      postgres_app_network: "192.168.0.0/24"   # optional remote access

    - role: "sa-ruby"
      ruby_version: "3.4.13"
      option_install_sampleapp: true
      option_install_nginx_passenger: true
      app_domain: myrailsapp.example.com
      app_db_host: localhost
      app_db_user: app_user
      app_db_password: app_password
      app_db_name: app_database
```

After the run, validate the passenger install manually:

```bash
sudo /usr/bin/passenger-config validate-install
sudo /usr/sbin/passenger-memory-stats
```

Or with the legacy entry point:

```bash
ansible-playbook -e role_under_test=sa-ruby tests/test.yml
```

## Development

Uses [molecule](https://molecule.readthedocs.io/) with two scenarios:

* `default` — libvirt/KVM, 6 platforms (ubuntu 22.04/24.04, debian 12/13,
  rocky9, alpine319). ubuntu2404 is the full acceptance pilot: it co-applies
  `softasap.sa_postgres` (installed from Ansible Galaxy via
  `molecule/default/requirements.yml`) and deploys the sample rails app
  against it. rocky9/alpine run the ruby toolchain only.
* `docker` — CI scenario, geerlingguy ubuntu 24.04/26.04 containers
  (toolchain + passenger, no systemd-dependent checks).

```bash
make init                      # poetry install
make molecule-docker           # CI suite
make molecule-libvirt          # local KVM suite
make molecule-libvirt-converge # iterate converge only (VMs persist)
```

See `molecule/INSTALL.rst` for libvirt host prerequisites.

For local development of the companion role, `.ansible/roles/softasap.sa_postgres`
is a symlink to a sibling `sa-postgres` checkout (gitignored, mirrors the
boilerplate convention); molecule otherwise installs the role from Galaxy.
