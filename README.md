# Snippets Box

Small personal tool to collect, tag, and retrieve code snippets from the command line. Built gradually as a solo evening/weekend project.

Goals
- Store snippets with title, language, tags, and free-form notes
- Full-text search across title, tags, notes, and content
- Simple local storage (JSONL) to avoid DB overhead
- Import/export to share or back up

Roadmap
- v0: CLI scaffold, config, storage format
- v1: add, list, view commands
- v2: search with scoring
- v3: edit, delete, import/export
- v4: optional TUI

Usage (planned)
- `snip add --title "..." --lang js --tags util,array --file path`
- `snip list --tag util`
- `snip show <id>`
- `snip search "debounce"`

Notes
- This is a learn-by-doing solo project. No runtime/build required.
