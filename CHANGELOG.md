# Changelog

## 0.3.2 (2026-12-18)
- Fix network monitor ignoring an explicit `expected_status` of `0`; the status is now compared whenever it is set (#47, thanks @hemanthexe)

## 0.3.1 (2026-11-30)
- Docker image now builds on `python:3.15-slim`; verified the full test suite, CLI and server mode inside it
- Update GitHub Actions: `actions/checkout` v7, `actions/setup-node` v7, `docker/build-push-action` v7, `docker/metadata-action` v6, `docker/setup-buildx-action` v4
- Keep `playsound==1.2.2` pinned: 1.3.0 still fails to build (`Failed to build 'playsound' when getting requirements to build wheel`, re-verified on Python 3.15); Dependabot now ignores it
- Fix Docker server: `/` returned HTTP 500 without bundled static files, and `/status` plus the error-response paths crashed because a route function shadowed FastAPI's `status` import

## 0.3.0 (2026-11-27)
- Add XMPP provider (`telert config xmpp`, `configure_xmpp`, `TELERT_XMPP_*`); requires optional `pip install "telert[xmpp]"` (slixmpp) (#12)
- Add multiple named targets per provider (e.g. `telert config discord --name alerts`, `--provider alerts` / `discord:alerts`) and a global `--config PATH` flag / `TELERT_CONFIG` env var to select the config file; existing configs keep working (#9)
- Fix custom endpoint provider sending invalid JSON for messages with quotes, backslashes or newlines; placeholder-like text inside a message is now left literal, unquoted placeholders keep their JSON type, and header placeholders are rendered (#35, thanks @KROFN)
- Fix macOS desktop notifications failing with accents or emoji by passing text to `osascript` as arguments (#28, thanks @JeanExtreme002)
- Add pytest test suite under `tests/`

## 0.2.9 (2026-09-28)
- Fix Docker build: `python3-distutils` no longer exists in the `python:3.13-slim` (Debian trixie) base image; drop it and the redundant `python3-setuptools`/`python3-wheel` apt packages (already installed via pip)
- Pin `playsound==1.2.2` to avoid the broken 1.3.0 sdist build (`OSError: could not get source code`) under pip build isolation
- Fix CLI misbehaving on any non-TTY stdin invocation (e.g. `docker run --rm <image> <command>` without `-it`, or CI runners): recognized subcommands (`config`, `status`, `hook`, `hook-filter`, `hook-check-filter`, `send`, `run`, `help`, `init`, `monitor`) and `--help`/`-h` now always go through normal argument parsing instead of being swallowed by pipeline (filter) mode
- Fix `SyntaxWarning: invalid escape sequence '\('` on import (`telert/messaging.py`) by marking the `prepare_telegram_plain_text` docstring as a raw string
- Bump Docker base image from `python:3.13-slim` to `python:3.14-slim`
- Bump CI dependencies: `actions/checkout` v4→v6, `actions/setup-python` v5→v6, `actions/setup-node` v4→v6, `actions/upload-artifact` v4→v6

## 0.2.8 (2026-01-12)
- Add hook message filtering with wildcard patterns
  - New `telert hook-filter` command to manage filters (add/remove/list/clear)
  - Filters use shell-style wildcards (*, ?, [seq]) to match commands
  - Filtered commands are silenced and won't trigger notifications

## 0.2.7 (2025-10-18)
- Add zsh support to hook functionality

## 0.2.6 (2025-08-27)
- Fix configure_endpoint and configure_email Python functions

## 0.2.5 (2025-06-20)
- Fix legacy telert config command

## 0.2.4 (2025-06-20)
- Fixes `telert init` command

## 0.2.3 (2025-06-04)
- Fixes for special characters in Telegram messages

## 0.2.2 (2025-05-29)
- Fixes for process monitoring

## 0.2.1 (2025-05-29)
- Made psutil a required dependency for better reliability
- Added comprehensive platform-specific error messages for psutil installation
- Improved troubleshooting documentation
- Added better error handling for platform-specific installation issues

## 0.2.0 (2025-05-29)
- Added monitoring support for logs, processes, and networks

## 0.1.46 (2025-05-29)
- Support multiple to emails in configure_email

## 0.1.45 (2025-05-28)
- Fix for making email fields optional

## 0.1.44 (2025-05-28)
- Fixes for email support as a notification provider

## 0.1.43 (2025-05-26)
- Fixed `telert init` command

## 0.1.42 (2025-05-26)
- Added email support as a notification provider

## 0.1.41 (2025-05-26)
- Added support for Telegram file sending for long messages (inspired by [Telepipe](https://github.com/Linuxmaster14/telepipe))

## 0.1.40 (2025-05-08)
- Added interactive `telert init` wizard for first-run setup
- Added `--quiet`, `--silent`, and `--verbose` flags to control console output

## 0.1.39 (2025-05-07)
- Fixed HTML and Markdown formatting for non-Telegram providers
- Added automatic tag stripping for providers that don't support formatting

## 0.1.38 (2025-05-06)
- Added support for HTML and Markdown messages in Telegram

## 0.1.36 (2025-05-02)
- Added Python process monitoring to VS Code extension
- Fixed issues with indentation when wrapping Python code blocks
- Enhanced smart function detection for multi-line function definitions
- Improved telert CLI installation and update logic
- Added configurable settings for process monitoring and CLI updates

## 0.1.35 (2025-05-02)
- Enhanced VSCode extension with Python function monitoring capabilities
- Added context manager and decorator right-click options in Python files
- Removed "Send Last Terminal Output" feature
- Improved marketing and discoverability for VSCode extension
- Positioned extension as a complete code command center

## 0.1.34 (2025-05-02)
- Fix issue with --version being sent on VS Code install
- Bump version to 0.1.34 across the codebase.

## 0.1.31 (2025-04-30)
- Bump version to 0.1.31 across the codebase.

## 0.1.30 (2025-04-30)
- Update Docker action

## 0.1.29 (2025-04-30)
- Dockerfile: add python3-setuptools and python3-wheel; use --no-build-isolation for pip install
- Bump project versions and references to 0.1.29 across codebase

## 0.1.28 (2025-04-30)
- Added Quick Pick configuration UI in the VS Code extension for notification providers
- VS Code extension now auto-installs and auto-updates the telert CLI
- Dockerfile: install python3-distutils to enable building wheels in slim images
- Bumped version numbers across project for release

## 0.1.27 (2025-04-30)
- Introduced consistent logo design with telert.png
- Updated VS Code extension icon and notification icons
- Enhanced Docker API with a professional web interface
- Improved API with static file serving and better user experience
- Included telert.png in package distribution
- Updated VS Code extension to version 0.1.1

## 0.1.26 (2025-04-29)
- Added Docker image with server and CLI modes
- Added GitHub Action for running commands with notifications
- Added GitLab CI template and CircleCI orb integrations
- Created VS Code extension for "Run in Terminal & Notify"
- Added detailed documentation for all new features

## 0.1.25 (2025-04-29)
- Clean docs folder

## 0.1.24 (2025-04-29)
- Added Discord as supported provider
- Additional handling for desktop notifications and error handling
- Fixed macOS desktop notifications (Issue #3)

## 0.1.22 (2025-04-29)
- Fixed macOS desktop notifications not appearing in WezTerm and some other terminal apps (Issue #3)
- Improved notification reliability on macOS by trying multiple methods with timeouts
- Added recommendation to use terminal-notifier on macOS for the best experience
- Enhanced error handling to prevent hangs when notification systems are unresponsive
- Added ENDPOINT.md file with detailed documentation for custom HTTP endpoints
- Improved documentation structure and readability in README.md

## 0.1.21 (2025-04-29)
- Added custom HTTP endpoint provider with configurable URLs, methods, headers, and payload templates
- Added support for variable substitution in endpoint URLs and payloads ({message}, {status_code}, etc.)
- Added configurable timeout for endpoint requests
- Added documentation for endpoint configuration via CLI and Python API

## 0.1.20 (2024-04-26)
- Added links for Replit, GitHub Actions to README and DigitalOcean, Vultr links


## 0.1.19 (2024-04-26)
- Added feedback message after telert commands run, showing which providers received the notification
- Added table of contents to README for improved documentation navigation

## 0.1.18
- Added multiple default providers support with priority ordering
- Added environment variable override for default provider with TELERT_DEFAULT_PROVIDER
- Implemented ability to send to multiple providers in the same message
- Enhanced environment variable support for all provider settings

## 0.1.17
- Added Pushover as notification provider for iOS and Android
- Added detailed documentation for Pushover configuration

## 0.1.16 and earlier
- Added Microsoft Teams support
- Added Slack support
- Added Desktop notifications support
- Added Audio notifications support
- Initial release with Telegram support