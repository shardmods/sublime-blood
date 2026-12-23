import json
from pathlib import Path
import plistlib
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
with ZipFile(root / 'Blood.sublime-package', 'w', ZIP_DEFLATED) as package:
    for file in sorted((root / 'tools').glob('*')):
        if file.suffix in ('.sh','.cjs'):
            package.write(file, 'tools/'+file.name)
    for name in ('blood_plugin.py', '.python-version', 'Default.sublime-commands', 'Blood.tmLanguage', 'Comments.tmPreferences', 'Blood.sublime-settings', 'LanguageServers.sublime-settings', 'LICENSE'):
        path = root / name
        if path.suffix in ('.tmLanguage', '.tmPreferences'):
            plistlib.loads(path.read_bytes())
        if path.suffix in ('.sublime-settings', '.sublime-commands'):
            json.loads(path.read_text(encoding='utf-8'))
        package.write(path, name)
