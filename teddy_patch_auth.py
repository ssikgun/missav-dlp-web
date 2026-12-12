from pathlib import Path
import hashlib


BOOTSTRAP = Path("teddy_bootstrap.py")
FINAL_BOOTSTRAP_SHA256 = '122a095341000518d560a3acccafcd9e8622e98c420e6f867bc47f750ff36cbd'


def replace_once(old, new, label):
    if hashlib.sha256(BOOTSTRAP.read_bytes()).hexdigest() == FINAL_BOOTSTRAP_SHA256:
        return
    text = BOOTSTRAP.read_text(encoding="utf-8")
    count = text.count(old)

    if count != 1:
        raise SystemExit(
            f"auth patch failed: {label}: expected 1 match, got {count}"
        )

    BOOTSTRAP.write_text(
        text.replace(old, new, 1),
        encoding="utf-8",
    )


def main():
    # browser-runtime patch runs before this patch in the Dockerfile.
    replace_once(
        "import teddy_browser_config\n",
        "import teddy_browser_config\nimport teddy_auth\n",
        "auth import",
    )

    # Install auth only after all existing route installers are present.
    replace_once(
        "teddy_proxy_pool.install(core, teddy_routing, teddy_network)\n",
        "teddy_proxy_pool.install(core, teddy_routing, teddy_network)\n"
        "teddy_auth.install(core)\n",
        "auth install",
    )

    print("auth runtime patch: OK")


if __name__ == "__main__":
    main()
