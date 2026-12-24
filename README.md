# Blood for Sublime Text

Blood editing, line comment toggling and syntax highlighting for `.blood` files. Highlighting works without the compiler.

1. Download [Blood.sublime-package](https://github.com/shardmods/sublime-blood/releases/latest/download/Blood.sublime-package).
2. In Sublime Text, choose **Preferences → Browse Packages**. Go up one directory and open **Installed Packages**.
3. Copy the downloaded file there without extracting it. Open a `.blood` file and check that the status bar shows **Blood**.

This package uses [Anomaly's Blood TextMate grammar](https://github.com/anomalyco/blood/tree/b9a28ff65e2aa96d4aeee3d4c0ed570508b41994/editors/textmate) converted to XML plist format with a `.blood` file association.

## Optional Blood Analyzer in 0.7

Official Blood remains the default. With LSP and Node installed, open a Blood file and run **Blood: Toggle Analyzer** in the command palette. Run it again to return to official Blood. Enable `show_inlay_hints` in LSP settings to see inline summaries.

On Linux x64, Apple Silicon and Windows x64, the first launch downloads [Blood Analyzer 0.1.3](https://github.com/sharifhsn/blood-analyzer/releases/tag/v0.1.3) with its matching standard library using curl and tar. The launcher checks the pinned SHA-256 before extraction. All three editors reuse the same versioned cache. Updates install automatically when an extension ships a newer pin. Offline mode (`BLOOD_OFFLINE=1`) and `BLOOD_AUTO_DOWNLOAD=0` allow cached copies only. Unsupported platforms and failed downloads fall back to official Blood. After a failed download, wait 30 seconds before restarting the servers to retry.

- Hover over a function to inspect possible reads, mutations and returned borrows. Analyzer also adds inline summaries for up to 24 functions per inlay request. Set `BLOOD_OWNERSHIP_HINTS=0` to keep just the native hints. Missing data does not imply a function is pure.
- Analyzer targets Blood 0.0.22. Editor Tools warns if the root manifest pins another version. Builds, tests and debugging still use official Blood. No project pins are changed.
- Both modes defer workspace indexing until needed. Workspace symbol search adds fuzzy matches such as `mard` for `mark_all_read`. Open buffers take precedence over disk.
- Windows x64 and Linux x64 (glibc 2.38+) use [community builds](https://github.com/shardmods/blood-editor-tools/releases/tag/analyzer-0.1.3-1) with two upstream fixes. Symbol lookups skip changed text when only an older snapshot is available, and Linux preserves literal backslashes in filenames. Apple Silicon uses the original upstream 0.1.3 build. [Build instructions and tests](https://github.com/shardmods/blood-editor-tools/tree/main/windows).

For a local server, set `BLOOD_SHARIFHSN_LSP` to an absolute executable path. It overrides the toggle. Unset it and restart to resume normal selection. Leave `BLOOD_EXECUTABLE` pointing to official Blood.

On startup, Editor Tools briefly launches the selected server without opening a project to check its capabilities. The tested fork takes over completion, signature help, type hints, rename, references, highlighting, semantic tokens and live lint. Its completion list replaces the companion’s suggestions and snippets. Formatting, call hierarchy, type and implementation navigation, custom rewrites and tasks stay available. Compiler-backed rename can refuse edits while the workspace has errors. If a custom executable fails to start, unset its override and restart.

[Build the tested fork](https://github.com/shardmods/blood-editor-tools/tree/34a8d17b108de3374b3c7126efb1fd46444b159d#build-the-tested-fork)

## Workspace editing

[Blood Editor Tools](https://github.com/shardmods/blood-editor-tools/tree/34a8d17b108de3374b3c7126efb1fd46444b159d) ships with the extension. It runs alongside the native server.

- Rename a function, constant or named type across files. The server checks closed files and unsaved buffers and refuses ambiguous edits. Review changes before saving. Dynamic dispatch, aliases and complex scopes can escape the source index.
- Complete attributes, derive lists, types, service requirements, providers, failures, struct fields and typed enum variants.
- Fix an entire `::` path at once, remove redundant derivations or add missing `len()` parentheses on known collection types. Select an expression to wrap it with `std.sys.Host`. Generate a test from a function and replace its intentionally failing assertion.
- Run and Build select the nearest package for the active file.

### Other editing tools

- Find references, highlight occurrences, explore direct calls in both directions, and jump to named types and explicit implementations. Each call site has its own range.
- See semantic highlighting, declaration comments in completions, and inferred hints for simple constructors and calls. Format selected lines or rename a simple local. Rename declines ambiguous scopes.
- Save to see compiler lint findings on matching declarations. Set `BLOOD_LINT_ON_SAVE=0` to opt out. Quick fixes can remove obsolete `let mut` syntax.
- On Linux with GDB, choose **Blood: Debug to cursor (GDB)** from code actions. Confirm to build the nearest package, stop at the line and step through the stack using prompts. Requires a saved file, a simple relative path without spaces and a program that needs no stdin.

Available commands depend on the editor's LSP client. The source index watches existing workspace folders and prioritizes open buffers. References, type hints and call hierarchy can miss complex expressions, aliases and dynamic dispatch. Use the compiler for validation.

## Enable language tools

Install [LSP](https://lsp.sublimetext.io/) 2.10 or later using Package Control. Leave the package named `Blood.sublime-package`. It copies the helper files to Sublime's cache and registers both servers for `source.blood`. Enable `show_inlay_hints` in LSP settings for parameter names. The command palette also provides **Blood** commands for testing, builds, linting and version management.

Install Node.js 20 or newer on the editor's PATH. No npm dependencies are needed. Open the directory containing `workspace.blood` or `package.blood`, then open a saved Blood file. Highlighting works independently of these servers.

- **Blood** runs the compiler's native `blood lsp` for live diagnostics, hover, definitions, document and workspace symbols, and folding.
- **Blood Editor Tools** adds completion for identifiers, workspace declarations and standard library names, snippets, signature help, parameter hints and formatting. Try typing `std.text.jo` or formatting a function containing `let x=1`.

Completion and hints use a source index, not compiler type inference. The helper scans up to 2,000 Blood files, skips hidden and generated directories, and reads the compiler's bundled standard library signatures when present. Restart the servers after switching versions or completing a first-time download to refresh the index. The formatter adjusts indentation and spacing while preserving statement boundaries. Native formatting is tracked in [Blood #1166](https://github.com/anomalyco/blood/issues/1166).

## Run and inspect code

Save the project first. Use **Blood tasks…** above the file or in code actions to check, lint, build, run, benchmark, preview lint fixes, inspect dependencies, list symbols or rerun failed tests. These commands execute your project's code. Only use them in trusted projects.

- Click **Run project** beside `main` to run the configured entry point.
- Click a literal test name to run just that file and name using `--exact`. Interpolated or escaped names are skipped.
- On a symbol, request code actions for compiler-reported callers, documentation or expanded code. Bare names are qualified with the current namespace. This lookup works best on declarations and fully qualified names. It does not resolve local aliases or perform workspace rename.

The editor controls how actions and messages appear. The helper shows up to 6,000 characters per result and runs noninteractive commands with a five-minute limit.

## Compiler setup

Use `BLOOD_EXECUTABLE` for a custom executable. Otherwise the launcher checks PATH, common Blood installation directories and its private cache. If no compiler is found on supported Linux or macOS hosts, it runs [Blood's official installer](https://github.com/anomalyco/blood/blob/v0.0.19/tools/install/install.sh) to download a stable release into `~/.cache/blood-editors` without changing the user default.

Set `BLOOD_AUTO_DOWNLOAD=0` before starting the editor to skip automatic installation, or `BLOOD_OFFLINE=1` for offline use. On other platforms install Blood manually.

Use the task menu to list managed versions, install a release, pin the project or change the user default. The project pin updates the Blood manifest. Install a managed version before selecting it. The private download cache is separate from the compiler's managed versions.

## Build

Run `python3 build.py` to validate the settings and property lists and create the package.

Run `node --test tests/*.cjs` to test the editor helper and task selection.

Community distribution under the [MIT license](LICENSE).
