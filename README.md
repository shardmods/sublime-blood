# Blood for Sublime Text

Syntax highlighting, line comment toggling and four-space indentation for `.blood` files. Highlighting works without the compiler.

1. Download [Blood.sublime-package](https://github.com/shardmods/sublime-blood/releases/latest/download/Blood.sublime-package).
2. In Sublime Text, choose **Preferences → Browse Packages**. Go up one directory and open **Installed Packages**.
3. Copy the downloaded file there without extracting it. Open a `.blood` file and check that the status bar shows **Blood**.

This package uses [Anomaly's Blood TextMate grammar](https://github.com/anomalyco/blood/tree/b9a28ff65e2aa96d4aeee3d4c0ed570508b41994/editors/textmate) converted to XML plist format with a `.blood` file association.

## Native language server

Install [Blood](https://github.com/anomalyco/blood) and make sure `blood --version` works. The editor uses your local `blood lsp` over standard input and output.

Install [LSP](https://lsp.sublimetext.io/) 2.10 or later using Package Control. The Blood package registers a server configuration for saved files with the `source.blood` scope.

If Blood is outside Sublime Text's PATH, use **Preferences → Package Settings → LSP → Language Servers** and add this entry to your user settings, adjusting the executable path.

```json
{
    "blood": {
        "enabled": true,
        "command": ["/absolute/path/to/blood", "lsp"],
        "selector": "source.blood",
        "schemes": ["file"]
    }
}
```

Open the folder containing `workspace.blood`, then open a `.blood` file and try Go to Definition on a function call. Blood 0.0.19 supports hover, definitions, document and workspace symbols, and folding ranges. It does not offer completion or find references.

## Build

Run `python3 build.py` to validate the settings and property lists and create the package.

Community distribution under the [MIT license](LICENSE).
