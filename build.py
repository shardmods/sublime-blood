from pathlib import Path
import plistlib
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
with ZipFile(root / 'Blood.sublime-package', 'w', ZIP_DEFLATED) as package:
    for name in ('Blood.tmLanguage', 'Comments.tmPreferences', 'Blood.sublime-settings', 'LICENSE'):
        path = root / name
        if path.suffix in ('.tmLanguage', '.tmPreferences'):
            plistlib.loads(path.read_bytes())
        package.write(path, name)
