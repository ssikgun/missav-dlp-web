from pathlib import Path
import hashlib


BOOTSTRAP = Path("teddy_bootstrap.py")
FINAL_BOOTSTRAP_SHA256 = 'f05e94846d9c42bc6704615ad208b45469379823895eeb448eadc53b2a5f96d6'
BOOTSTRAP_IS_FINAL = hashlib.sha256(BOOTSTRAP.read_bytes()).hexdigest() == FINAL_BOOTSTRAP_SHA256
text = BOOTSTRAP.read_text(encoding="utf-8")


def replace_once(old, new, label):
    global text
    if BOOTSTRAP_IS_FINAL:
        return
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"downloader admin patch failed: {label}: expected 1 match, got {count}")
    text = text.replace(old, new, 1)


replace_once(
    "import teddy_auth\n",
    "import teddy_auth\nimport teddy_downloader_admin\n",
    "admin import",
)
replace_once(
    "teddy_auth.install(core)\n",
    "teddy_auth.install(core)\nteddy_downloader_admin.install(core)\n",
    "admin install after authentication",
)
if not BOOTSTRAP_IS_FINAL:
    BOOTSTRAP.write_text(text, encoding="utf-8")
print("downloader admin runtime patch: OK")
