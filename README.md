# Blood for Sublime Text

Syntax highlighting, line comment toggling and four-space indentation for `.blood` files. No Blood compiler is required.

1. Download [Blood.sublime-package](https://github.com/shardmods/sublime-blood/releases/latest/download/Blood.sublime-package).
2. In Sublime Text, choose **Preferences → Browse Packages**. Go up one directory and open **Installed Packages**.
3. Copy the downloaded file there without extracting it. Open a `.blood` file and check that the status bar shows **Blood**.

This package uses [Anomaly's Blood TextMate grammar](https://github.com/anomalyco/blood/tree/b9a28ff65e2aa96d4aeee3d4c0ed570508b41994/editors/textmate) converted to XML plist format with a `.blood` file association. It does not start a language server.

## Build

Run `python3 build.py` to validate the property lists and create the package.

Community distribution under the [MIT license](LICENSE).
