---
tags: [session,repo-sa-ruby,develop,ruby-upgrade,release-1.4.0,molecule-libvirt]
Tags: session,repo-sa-ruby,develop,ruby-upgrade,release-1.4.0,molecule-libvirt
---

# Session: sa-ruby boilerplate upgrade 1.3.0 (2026-12-08 15:59 UTC)

## Overview

Modernizing `sa-ruby` from the legacy 2018 stack (Ruby 2.4.4, ruby-install 0.6.1,
ansible 2.9 syntax, Travis CI, 24 stale Dockerfiles) to the `sa-A-sample` boilerplate.
Master plan: `~/.claude/plans/recall-memory-how-we-distributed-whale.md`, mirrored in
`.ai-files/memory-bank/plans/ruby-upgrade-boilerplate-1.3.0.md`.

## Workout goals

- Upgrade defaults to Ruby 3.4.13, chruby 0.3.9, ruby-install 0.10.2
- Cover most distributions (Ubuntu 22.04/24.04, Debian 12/13, EL9, Alpine 3.19)
- Introduce GitHub workflows (ci.yml + release.yml) per boilerplate pattern
- Molecule: default (libvirt, 6 platforms) + docker (CI) scenarios
- Acceptance tests co-applying `sa_postgres` from Ansible Galaxy (boilerplate example pattern)
- Detailed README example kept (legacy style, modernized)
- Release as 1.3.0 after matrix is green

## Progress

- [x] Phase 0: assess legacy role (defaults/tasks/meta/tests inventoried)
- [x] Phase 1: role port — defaults (family build-deps, new pins), tasks FQCN rewrite
      (main/ch_ruby/ruby_install/ruby/nginx_passenger/ruby_app_stub), handlers,
      meta platforms, tests/test.yml include_role
- [x] Phase 2a: tooling copied from boilerplate (pyproject, poetry.lock, ansible-lint,
      yamllint, Makefile w/ pipenv→poetry fix, pre-commit, LICENSE, .gitignore merge)
- [x] Phase 2b: molecule scenarios — default extended to 6 platforms with passenger
      gating; docker + CI workflows verbatim (role-agnostic)
- [x] Legacy deleted: .travis.yml, 24 × tests/Dockerfile.*, setup scripts
- [x] README rewritten (detailed example restoration in progress per user request)
- [x] Phase 3: postgres acceptance wiring — galaxy `softasap.sa_postgres` 2.7.0
      verified installable; `molecule/default/requirements.yml` + `dependency: galaxy`
      added; converge co-applies postgres on ubuntu2404 pilot (postgresql_version 16,
      option_create_app_user, sampleapp on); verify.yml gained postgres/app/
      passenger_ruby asserts; README detailed example restored (postgres companion
      + sample app + passenger, per user request)
- [ ] Phase 4: validate — lint, molecule syntax, converge-first gate on 6 VMs, full tests
- [ ] Phase 5: release 1.3.0 (workflows enable, tag, Galaxy import)

### Update - 2026-12-08 16:05 UTC

**Summary**: Completed phase 3 — postgres acceptance wiring + detailed README restoration

**Git Changes** (branch develop, last commit 15622e1):
- Modified: README.md, defaults/main.yml, handlers/main.yml, meta/main.yml,
  tasks/{main,ch_ruby,ruby_install,ruby,nginx_passenger,ruby_app_stub}.yml, tests/test.yml
- Deleted: .travis.yml, 24 × tests/Dockerfile.*, tests/{initctl_faker,inventory,setup,setup_local.sh}
- Added: .github/workflows/{ci,release}.yml, molecule/ (default 6-platform + docker),
  pyproject.toml, poetry.lock, poetry.toml, .python-version, .ansible-lint, .yamllint,
  Makefile (pipenv→poetry fix), .pre-commit-config.yaml, LICENSE, merged .gitignore,
  molecule/default/requirements.yml, .ansible/roles/softasap.sa_postgres symlink,
  .ai-files plan + session files

**Todo Progress**: 3 of 5 phases complete; next = validation gate
- ✓ Phase 0-2: assess, role port, tooling+molecule copy
- ✓ Phase 3: postgres acceptance (galaxy softasap.sa_postgres 2.7.0; ubuntu2404 pilot)
- ⏳ Phase 4: lint + molecule syntax + converge-first gate on 6 libvirt VMs
- ⏳ Phase 5: release 1.3.0

**Details**: Executing plans .ai-files/memory-bank/plans/ruby-upgrade-boilerplate-1.3.0.md
+ ~/.claude/plans/recall-memory-how-we-distributed-whale.md. Decisions stored in
repo-memory 6632afff. Lint subagent running in background on the tree.

### Update - 2026-12-08 19:10 UTC

**Summary**: Converge gate GREEN on all 6 libvirt platforms (round 8, exit 0)

**Progress since last update**:
- ansible-lint 14→0 violations (role_name/namespace, Alpine meta all, rotated
  passenger key, CRB/EPEL block, changed_when/mode fixes)
- Passenger signing key ROTATION discovered + fixed (new key C6F448ED..., old
  561F9B9CAC40B2F7 signs nothing; direct key URL 404 → keyserver fetch)
- dash pipefail fix (executable: /bin/bash); apt cache invalidation reworked
- rocky9: CRB+EPEL for libyaml/gdbm-devel; VM recreated twice (ssh kex resets
  after failed dnf transaction); molecule state.yml flags reset for clean recreate
- Sample app: rails-devise UNRUNNABLE (pins bundler < 2.0) → swapped to
  GENERATED rails app (--database=postgresql) via community.general.gem +
  rails new; db:prepare exercises co-applied sa_postgres end-to-end
- Destroy-rebuild loop made idempotent (stat guard)
- Round 8 recap: 6/6 hosts failed=0; 4 hosts changed=0 (idempotence preview)

**Running now**: full `molecule test -s default` (official idempotence + verify)
**Next**: docker scenario → workflows enable + push → release 1.3.0

### Update - 2026-12-11 21:30 UTC (post fan-replacement resume)

**Summary**: Session resumed after host CPU-fan replacement (hard power-off
killed the 2026-12-08 final run mid-idempotence). All /tmp logs wiped, VMs
survived as shut-off domains — destroyed for a clean restart.

**Events since 2026-12-08**:
- Restart: destroy + full test → converge 6/6 green (rocky9 survived with
  settle-wait + 4GB), but rocky9 died at IDEMPOTENCE re-connect ~30 min
  post-creation (3rd fresh-box death; box lifetime pattern ~30 min)
- CI workflow per user directive: molecule docker job COMMENTED OUT —
  lint-only CI now
- Boilerplate hint added to sa-A-sample/AGENTS.md §2c (cloud-init settle
  wait + kex-reset symptom signature)
- Decision (user): one more attempt → died again → caveat release
- rocky9 commented out of molecule.yml (EL9 stays in meta/main.yml;
  README documents the box quirk + how to re-enable)
- Official 5-platform full cycle RUNNING (b8akvefnp) for the release
  artifact; version.txt → 1.3.0, README caveat added

**On green**: commit → push develop (lint-only CI) → enable workflows if
needed → tag 1.3.0 → confirm Galaxy import

### Update - 2026-12-11 23:32 UTC

**Summary**: Release validation loop — runs 3, 4, 5 (in flight)

**Git Changes** (branch develop):
- Modified additionally since last update: molecule/default/verify.yml,
  molecule/default/molecule.yml (rocky9 commented), tasks/nginx_passenger.yml,
  tasks/ruby_app_stub.yml, templates/nginx_app.conf.j2, README.md, version.txt (1.3.0),
  .github/workflows/ci.yml (molecule job commented → lint-only CI)

**Validation history**:
- Run 3 (5pl3): converge died at nginx -t — my lineinfile regexp escaping bug
  (single-quoted YAML '\\s' → literal backslash: regexp never matched →
  lineinfile INSERTED duplicate passenger_ruby → duplicate directive).
  Root-cause verified via docker container + dpkg-deb inspection:
  libnginx-mod-http-passenger ships /etc/nginx/conf.d/mod-http-passenger.conf
  with ACTIVE passenger_ruby /usr/bin/passenger_free_ruby
- Fixed: single-backslash regexps; passenger_ruby now edits the shipped conf;
  verify greps target that file; sample-app verify paths → /var/www/app/...;
  vhost root → /var/www/app/public
- Run 4 (5pl4): Idempotence completed successfully (official ✅) — failed ONLY
  on the old loop-form sample-app assert ('item' undefined)
- Run 5 (5pl5, IN FLIGHT): flattened verify asserts (3 explicit stat+assert
  pairs); at compile plateau, 0 fatals, healthy curve identical to run 4

**Todo Progress**: release prep staged (version 1.3.0, README caveat, CI
lint-only); on run 5 TEST_EXIT=0 → commit → push → tag 1.3.0 → Galaxy check

---

## Session End — 2026-12-15 (final summary)

### Duration
2026-12-08 15:59 UTC → 2026-12-14 09:58 CET (release merge). ~6 days wall-clock
across 3 working sessions; interrupted once by host CPU-fan replacement
(hard power-off killed the 2026-12-08 final run mid-idempotence).

### Outcome: RELEASED as 1.4.0 (planned 1.3.0 bumped at release)
- Tag `1.4.0` → release merge `2ed2848`; tag merged back into develop (`04dfa8d`).
- Final pins: Ruby **3.4.13**, chruby 0.3.9, ruby-install 0.10.2.

### Git summary
- **Commits on develop**: `05b3c09` (upgrading to current LTS ruby — the whole
  boilerplate port), `7de9297` (Bumps version to 1.4.0); plus release flow
  `2ed2848` (merge release/1.4.0) and `04dfa8d` (merge tag back).
- **Files changed**: 65 total — 27 added, 25 deleted, 13 modified; +3189/−1929.
- **Added**: .github/workflows/{ci,release}.yml, molecule/ (default 5-platform
  active + docker scenario), pyproject.toml, poetry.lock, Makefile,
  .ansible-lint, .yamllint, .pre-commit-config.yaml, .gitattributes, .gitignore.
- **Deleted**: .travis.yml, 24 × tests/Dockerfile.*, tests/{setup,inventory,
  initctl_faker,setup_local.sh}.
- **Modified**: defaults, handlers, meta, tasks/{main,ch_ruby,ruby_install,
  ruby,nginx_passenger,ruby_app_stub}.yml, templates/nginx_app.conf.j2,
  tests/test.yml, README.md, version.txt.
- **Final status**: tree clean except untracked `AGENTS.md`, `CLAUDE.md`,
  `LICENSE` (never committed).

### Key accomplishments
- Legacy 2018 stack (Ruby 2.4.4, ansible 2.9 syntax, Travis, 24 stale
  Dockerfiles) → boilerplate-modernized role, ansible-lint clean (14→0).
- Molecule: default scenario (libvirt, 6 platforms defined; rocky9 commented
  out — see caveat), docker scenario, GH Actions CI (lint-only) + release.yml.
- Postgres acceptance: galaxy `softasap.sa_postgres` co-applied; generated
  Rails app (`rails new --database=postgresql`) exercises db end-to-end.

### Problems encountered & solutions
- **Passenger signing key rotation**: old key 561F9B9CAC40B2F7 signs nothing;
  fixed via keyserver fetch of new key.
- **Duplicate passenger_ruby directive** (run 3): libnginx-mod-http-passenger
  ships an ACTIVE `/etc/nginx/conf.d/mod-http-passenger.conf`; solution edits
  the shipped conf directly.
- **lineinfile regexp escaping bug**: single-quoted YAML `'\\s'` yields literal
  backslash → regexp never matched → duplicate line inserted. Fix: single
  backslash in single quotes.
- **rocky9 libvirt box dies ~30 min after creation** (3 fresh-box deaths, ssh
  kex reset post-dnf transaction): workaround settle-wait + 4GB RAM; still
  died at idempotence re-connect → commented out of molecule.yml, EL9 kept in
  meta, README documents re-enable steps.
- **rails-devise sample unrunnable** (pins bundler < 2.0) → swapped to
  freshly generated Rails app.
- Host power loss mid-run: VMs survived as shut-off libvirt domains; destroy
  + `molecule state.yml` flag reset for clean recreate.

### Breaking changes / important findings
- Version 1.4.0 defaults to Ruby 3.4.13 under chruby (was 2.4.4 system-wide).
- CI is **lint-only** — molecule docker job commented out (user decision).
- rocky9/EL9 untested in CI; documented caveat in README.

### What wasn't completed
- rocky9 EL9 validation (blocked by box quirk — documented, not fixed).
- `LICENSE`, `AGENTS.md`, `CLAUDE.md` remain untracked/uncommitted.
- Ansible Galaxy import confirmation for 1.4.0 not recorded in session.

### Lessons / tips for future developers
- YAML single-quoted regexps: one backslash is enough; `'\\s'` is a literal
  backslash — this class of bug silently turns replace into insert.
- Vendor-packaged nginx conf.d files can carry live directives; grep the
  shipped file before assuming your template owns the config.
- Molecule libvirt box lifetimes can be short and host-dependent — converge
  green twice ≠ idempotence will run; budget for box recreation loops.
- Release flow used: release/1.4.0 branch → merge → tag → merge tag to
  develop.

#ruby-upgrade #release-1.4.0 #molecule-libvirt
