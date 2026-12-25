"""Run the production build locally on one port.

    python scripts/serve_local.py                 # contact form hidden
    python scripts/serve_local.py --fake-mail     # form on, mail printed only
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--port", type=int, default=8000)
parser.add_argument("--fake-mail", action="store_true")
args = parser.parse_args()

env = os.environ.copy()
env.setdefault("SITE_URL", f"http://localhost:{args.port}")
env.setdefault("REFLEX_API_URL", f"http://localhost:{args.port}")
env["PYTHONUTF8"] = "1"
if args.fake_mail:
    sys.path.insert(0, str(ROOT))
    from tests.fake_smtp import FakeSMTP

    FakeSMTP(8025, echo=True).start()
    env.update(
        SMTP_HOST="127.0.0.1",
        SMTP_PORT="8025",
        SMTP_SECURITY="none",
        SMTP_FROM="portfolio@localhost.test",
        CONTACT_RECIPIENT="inbox@localhost.test",
    )

raise SystemExit(
    subprocess.call(
        [sys.executable, "-m", "reflex", "run", "--env", "prod", "--single-port",
         "--backend-port", str(args.port), "--frontend-port", str(args.port)],
        cwd=ROOT,
        env=env,
    )
)
