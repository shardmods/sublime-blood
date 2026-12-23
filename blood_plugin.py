"""Expose bundled servers to Node even when installed as a zipped package."""
import os
import shutil
import tempfile

import sublime
import sublime_plugin


def tools_path():
    return os.path.join(sublime.cache_path(), "Blood", "0.6.0")


def plugin_loaded():
    directory = tools_path()
    os.makedirs(directory, exist_ok=True)
    for name in ("compiler.cjs", "install.sh", "tools.cjs", "actions.cjs"):
        content = sublime.load_binary_resource("Packages/Blood/tools/" + name)
        with tempfile.NamedTemporaryFile(dir=directory, delete=False) as tmp:
            tmp.write(content)
        os.replace(tmp.name, os.path.join(directory, name))
    if not shutil.which("node"):
        # Keep the existing compiler integration available without Node.
        settings = sublime.load_settings("LanguageServers.sublime-settings")
        native = settings.get("blood", {})
        if native.get("command", [""])[0] == "node":
            fork = os.getenv("BLOOD_SHARIFHSN_LSP", "")
            valid = os.path.isabs(fork) and os.path.isfile(fork) and os.access(fork, os.X_OK)
            native["command"] = [fork if valid else os.getenv("BLOOD_EXECUTABLE") or "blood", "lsp"]
            settings.set("blood", native)


class BloodTaskCommand(sublime_plugin.WindowCommand):
    def run(self, args):
        view = self.window.active_view()
        if not view or not view.file_name():
            return
        if view.is_dirty():
            sublime.status_message("Save the Blood file before running a task.")
            return
        if args[0] == "toolchain" and args[1] != "list":
            self.window.show_input_panel(
                "Blood version (X.Y.Z)", "", lambda v: self.version(args, v), None, None)
        else:
            self.launch(args)

    def version(self, args, value):
        parts = value.split(".")
        if len(parts) != 3 or not all(part.isdigit() for part in parts):
            sublime.error_message("Expected a version like 0.0.19")
            return
        self.launch(args + [value])

    def launch(self, args):
        view = self.window.active_view()
        if not view or not view.file_name():
            return
        file = view.file_name()
        cwd = os.path.dirname(file)
        here = cwd
        while True:
            if os.path.isfile(os.path.join(here, "workspace.blood")):
                cwd = here
                break
            if os.path.isfile(os.path.join(here, "package.blood")):
                cwd = here
                if args[0] in ("build", "run"):
                    break
            parent = os.path.dirname(here)
            if here == parent:
                break
            here = parent
        command = [os.getenv("BLOOD_EXECUTABLE") or "blood"]
        if shutil.which("node"):
            command = ["node", os.path.join(tools_path(), "compiler.cjs")]
        self.window.run_command("exec", {
            "cmd": command + [file if a == "@file" else a for a in args],
            "working_dir": cwd,
        })
