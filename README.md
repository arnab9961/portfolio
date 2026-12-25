# DM Rafiun Bin Masud – Portfolio

A personal portfolio written in Python with [Reflex](https://reflex.dev) 0.12 and
hand-written CSS. No Tailwind, no component library, no database.

## Requirements

- Python 3.11+
- Internet access on first run (Reflex downloads its frontend tooling)

## Install (Windows PowerShell)

```powershell
python -m venv .venv
```
```powershell
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
```

On Linux or macOS use `.venv/bin/python`.

## Run locally

Development, with hot reload, on http://localhost:3000:

```powershell
.\.venv\Scripts\reflex run
```

Production build on one port, http://localhost:8000:

```powershell
.\.venv\Scripts\python scripts/serve_local.py
```

Add `--fake-mail` to show the contact form and print submissions in the terminal
instead of sending them.

## Test

```powershell
.\.venv\Scripts\python -m pytest
```
```powershell
.\.venv\Scripts\python scripts/check_links.py
```

## Editing content

| What | File |
|---|---|
| Name, headline, About, education, social links | `portfolio/data/profile.py` |
| Experience timeline | `portfolio/data/experience.py` |
| Projects (cards and detail pages) | `portfolio/data/projects.py` |
| Publications | `portfolio/data/research.py` |
| Skills | `portfolio/data/skills.py` |
| Colours, type, layout, motion | `assets/styles/theme.css` |
| CV | replace `assets/files/DM_Rafiun_Bin_Masud_CV.pdf` |

Empty links and images are hidden, never shown as dead buttons. To add a
screenshot, put it in `assets/projects/` (about 640×360, WebP) and set
`image="/projects/name.webp"`.

After changing the name or headline, rebuild icons and the social image:

```powershell
.\.venv\Scripts\python scripts/build_assets.py
```

Pass `--photo path\to\portrait.jpg` to replace the profile photograph.

## Structure

```
portfolio/            application package
  data/               all editable content
  components/         navbar, footer, buttons, cards, headings, icons
  pages/              home and its sections, project detail pages
  state/              mobile menu and contact form state
  services/           validation, rate limiting, SMTP delivery
  config.py  seo.py  portfolio.py
assets/               styles, font, images, icons, CV
deploy/nginx/         container and host Nginx configuration
scripts/              local server, asset builder, link checker
tests/
Dockerfile  docker-compose.yml  rxconfig.py  .env.example
```

## Environment variables

| Variable | Needed | Purpose |
|---|---|---|
| `SITE_URL` | production | Public origin, used for canonical, Open Graph, sitemap, robots. Build time. |
| `REFLEX_SECRET_KEY` | production | Signs browser sessions. 32+ random bytes. |
| `REFLEX_API_URL` | set by Compose | Where the browser reaches the backend. Same as `SITE_URL`. |
| `REFLEX_TRUSTED_PROXY_HOPS` | production | Proxies in front, so rate limiting sees the real visitor. Default `2`. |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD` | contact form | Mail server. |
| `SMTP_SECURITY` | contact form | `starttls` (default), `ssl`, or `none` for local testing. |
| `SMTP_FROM` | contact form | Sender address; defaults to the username. |
| `CONTACT_RECIPIENT` | optional | Inbox for messages; defaults to the contact email. |
| `CONTACT_EMAIL` | optional | Public email. Empty hides it. Build time. |
| `PROFILE_IMAGE` | optional | Path under `assets/`. Empty hides the photo. Build time. |
| `CV_URL` | optional | Link to a CV hosted elsewhere. Build time. |
| `LOG_LEVEL` | optional | Default `INFO`. |
| `WEB_PORT` | optional | Host port of the web container. Default `8080`. |

"Build time" means the value is baked into the static pages: rebuild after changing it.

## Contact form

It is shown only when a mail server is configured. Submissions are validated on
the server, filtered with a honeypot and a minimum fill time, and limited to 3
per visitor per 10 minutes (30 per hour site-wide). Success is reported only
after the mail server accepts the message.

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md).
