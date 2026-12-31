# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]
### Bug Fixes

- **tests:** Make router discovery test order-independent (#6)

- **pre-commit:** Drop leaked canonical-drift local hooks (#28)

- **ci:** Sonar key chrysa_django-autoload + real sources (src) + bump scanner (#30)

- **ci:** Sonar key chrysa_django-autoload + real sources (src) + bump scanner (#35)

- Resolve SonarCloud BLOCKER S6687 — remove hardcoded Django SECRET_KEY (#39)

- **hooks:** Guard claude hook commands against missing hook files (#89)

- **ci:** Repair SonarCloud coverage pipeline (#109)

- **ci:** Sonar.sources=src (package is src-layout) (#111)

- Address audit findings (#117)

- **ape:** Resolve ape_hook path via $CLAUDE_PROJECT_DIR

- **ci:** Restore workflow triggers and drop failing schedules (#186)

- **ape:** Read the prompt from the hook JSON and inject the spec once per session (#179)

- **conf:** Accept explicit config= so AUTOLOAD is honoured at settings-build time (#194)

- **ci:** Grant labeler the issues and pull-requests write scopes (#195)


### CI

- Add GitHub Actions matrix (Python 3.14 x Django 4.2/5.1/5.2)

- **secret-scan:** Use reusable workflow (fixes gitleaks 403 perms) (#7)

- **secret-scan:** Use reusable workflow (fixes gitleaks 403 perms) (#8)

- Use reusable chrysa ci-python workflow (#21)

- Pin chrysa/github-actions reusable workflows to @v1.2.0 (#24)

- **pre-commit:** Exclude .claude/ from all hooks (#52)

- Adopt guideline-checker as a blocking pre-commit gate (#65)

- Bump guideline-checker to v1.15.4 (installs on py3.12) (#66)

- Run CI on develop, the branch every feature PR targets (#93)

- Pin chrysa/github-actions at v1.6.0 (#95)

- Concurrency group and job timeouts (annexe CI-030, CI-031) (#98)

- Concurrency group and job timeouts (annexe CI-030, CI-031) (#100)

- Concurrency group and job timeouts (annexe CI-030, CI-031) (#103)

- Pin third-party actions by commit SHA (CI-010) (#107)

- **secret-scan:** Use reusable workflow (fixes gitleaks 403 perms) (#8)

- Ops-sync (Shortcut+Slack)

- **release:** Publish to PyPI via OIDC Trusted Publishing (drop token) (#119)

- Accept a linked GitHub issue in the PR link gate (open-source repo) [sc-5278] (#180)


### Documentation

- Add GitHub Copilot instructions (org standard) (#12)

- Add runnable demo project showing auto-discovery (#13)

- **architecture:** Add root ARCHITECTURE.md overview (#159)

- **claude:** Correct false factual claims in agent instructions (#160)


### Features

- Initial django-autoload package

- Native RQ and django-rq support via autodiscover_jobs (#10)

- **settings:** Add apply_settings to inject a mapping onto a module at runtime (#15)

- **conf:** Make settings access lazy and add explicit overrides (#123)

- **ape:** Add APE v2 project-scope hook (#156)

- **claude:** Add library API compat skill, changelog preview, and compat reviewer agent (#162)


### Miscellaneous

- **standards:** Realign gitignore + pre-commit + sonar (#1)

- **dependabot:** Add Dependabot configuration (#3)

- **config:** Normalize repo to chrysa standard (#11)

- **claude:** Dump general agents + .mcp.json (lib) + settings (#14)

- Add CLAUDE.md and Makefile (standards compliance) (#16)

- Sync chrysa shared standards (#25)

- **standards:** Add CODEOWNERS + release workflow (#26)

- Sync chrysa shared standards (#27)

- Sync chrysa shared standards (#29)

- Sync chrysa shared standards (#31)

- Sync chrysa shared standards (#32)

- Sync chrysa shared standards (#36)

- Sync chrysa shared standards (#38)

- Sync chrysa shared standards (#40)

- **standards:** Distribute shared standards (Notion logging convention) (#43)

- Sync chrysa shared standards (#44)

- Sync chrysa shared standards (#45)

- **claude:** Sync .claude config (#48)

- Sync chrysa shared standards (#50)

- Sync chrysa shared standards (#51)

- **pre-commit:** Bump pre-commit-tools v0.1.1-95 -> v0.1.1-97 (activate detection hooks) (#53)

- Sync chrysa shared standards (#56)

- Sync chrysa shared standards (inline model, full) (#58)

- Sync chrysa shared standards (#57)

- Sync chrysa shared standards (#59)

- Sync chrysa shared standards (#60)

- Sync chrysa shared standards (#61)

- Sync chrysa shared standards (#64)

- Sync chrysa shared standards (#67)

- **standards:** Inline the managed standards block and drop the vendored copy (#69)

- Sync chrysa shared standards (#70)

- Sync chrysa shared standards (#71)

- **lint:** Scope markdownlint to this repo's own docs (#73)

- Sync chrysa shared standards (#72)

- **repo:** Drop opencode.json and the unfilled DECISIONS template (#75)

- Sync chrysa shared standards (#76)

- Sync chrysa shared standards (#77)

- Bump guideline-checker v1.15.4 -> v1.30.10 (clears RegExp.exec() false positive) (#78)

- Sync chrysa shared standards (#81)

- Sync chrysa shared standards (#82)

- Sync chrysa shared standards (#83)

- Sync chrysa shared standards (#84)

- Sync chrysa shared standards (#85)

- Sync chrysa shared standards (#86)

- Sync chrysa shared standards (#87)

- Sync chrysa shared standards (#91)

- Sync chrysa shared standards (#92)

- **ci:** Pin third-party actions by commit SHA (#94)

- Sync chrysa shared standards (#96)

- Sync chrysa shared standards (#97)

- Sync chrysa shared standards (#99)

- Sync chrysa shared standards (#101)

- Sync chrysa shared standards (#102)

- Sync chrysa shared standards (#104)

- Sync chrysa shared standards (#105)

- Sync chrysa shared standards (#106)

- Sync chrysa shared standards (#112)

- Sync chrysa shared standards (#113)

- Sync chrysa shared standards (#114)

- Sync chrysa shared standards (#115)

- Sync chrysa shared standards (#116)

- Add check-no-env-files hook (AG-005) (#118)

- Sync chrysa shared standards (#120)

- Sync chrysa shared standards (#121)

- Sync chrysa shared standards (#124)

- Sync chrysa shared standards (#125)

- Sync chrysa shared standards (#126)

- Add canonical ci Makefile target (#128)

- Wire graphify into Claude Code tooling (#130)

- Fix settings.json hook format to matcher+hooks array (#131)

- Sync chrysa shared standards (#57)

- Dependabot

- CODEOWNERS

- PR template

- Retire ops-sync

- Sync chrysa transverse standards (#132)

- Sync chrysa transverse standards

- **ci:** Pin third-party actions by commit SHA (#90)

- Merge standards sync into develop

- Sync chrysa shared standards (#134)

- Sync chrysa shared standards (#135)

- **deps:** Bump chrysa/github-actions/.github/workflows/lint-python.yml (#136)

- **deps:** Bump chrysa/github-actions/.github/workflows/dependabot-auto-merge.yml (#137)

- **deps:** Bump gregsdennis/dependencies-action from 1.4.2 to 1.4.3 (#138)

- **deps:** Bump chrysa/github-actions/.github/workflows/secret-scan.yml (#139)

- **deps:** Bump chrysa/github-actions from 1.8.1 to 1.8.2 (#140)

- Sync chrysa shared standards (#141)

- Sync chrysa shared standards (#142)

- Sync chrysa shared standards (#143)

- Sync chrysa shared standards (#144)

- Sync chrysa shared standards (#145)

- **ci:** Standardize dependabot config (grouped GA, 7d cooldown, Friday cron) [skip ci]

- **ci:** Remove pre-commit autoupdate workflow

- **deps:** Bump chrysa/github-actions/.github/workflows/dependabot-auto-merge.yml (#150)

- **deps:** Bump chrysa/github-actions from 1.8.2 to 1.9.0 (#149)

- **deps:** Bump chrysa/github-actions/.github/workflows/lint-python.yml (#148)

- **deps:** Bump chrysa/github-actions/.github/workflows/secret-scan.yml (#147)

- **deps:** Bump softprops/action-gh-release from 3.0.2 to 3.0.3 (#146)

- Sync chrysa shared standards (#152)

- Sync chrysa shared standards (#153)

- Sync chrysa shared standards (#154)

- Sync chrysa shared standards (#155)

- **standards:** Sync canon — add STD-AIORCH-001 (local AI orchestration) (#157)

- **claude:** Add concise output-style to .claude (#158)

- **claude:** Non-blocking .claude config drift pre-commit hook (#161)

- Sync chrysa shared standards (#164)

- Sync chrysa shared standards (#165)

- Apply prism-ai-lint repairs and generated config (#171)

- Target Django 5.2/6.x and Python 3.13+ (alpha 0.1.0a1) (#172)

- Remove the general-* agent pack from this project's context (#173)

- Apply prism-ai-lint at full capacity (#175)

- Align Claude Code and Codex rules with prism-ai-lint --align (#182)

- Sync chrysa shared standards (#183)

- **standards:** Apply repo standard and native linter rules [sc-5816] (#187)

- **agents:** Run review and security subagents on sonnet [sc-6023] (#189)

- Apply prism-ai-lint v3.1.0 (#191)

- **mcp:** Drop token-based github and notion servers from .mcp.json (#188)


### Refactor

- **packaging:** Setuptools backend + single-source __version__ (#17)


### Tests

- Cover system checks, app settings discovery, package components (#9)


### Build

- **uv:** Migrate to native uv (UV-STANDARD) (#193)


<--apply generated by [git-cliff](https://git-cliff.org) -->
