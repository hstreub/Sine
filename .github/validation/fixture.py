# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.
import base64
import io
import zipfile
from pathlib import Path

archive = io.BytesIO()
with zipfile.ZipFile(archive, "w") as fixture:
    fixture.writestr(
        "mod/chrome.css", ":root { --sine-validation: applied !important; }"
    )
    fixture.writestr("mod/userContent.css", ":root { --sine-content-test: applied; }")
    fixture.writestr(
        "mod/preferences.json",
        '[{"property":"validation.flag","label":"Test flag","type":"checkbox","defaultValue":false}]',
    )
    fixture.writestr(
        "mod/validation.uc.js",
        """document.documentElement.setAttribute("validation-js", "active");
window.addUnloadListener(() => document.documentElement.removeAttribute("validation-js"));""",
    )
test = Path(".github/validation/mod.js.txt").read_text()
Path("tests/mod.test.js").write_text(
    test.replace("ZIP_BYTES", base64.b64encode(archive.getvalue()).decode())
)
