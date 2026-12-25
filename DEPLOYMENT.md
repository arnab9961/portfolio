# Deploying to an Ubuntu VPS

```
browser ─HTTPS─> Nginx on the VPS (Certbot) ─> web container (static files)
                                                 └─ /_event, /ping ─> backend container
```

Replace `example.com` with your domain throughout. Point its `A` record (and
`www`, if used) at the server first. These commands run on the VPS in bash.

## 1. Install Docker, Nginx and Certbot

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y nginx certbot python3-certbot-nginx ufw
curl -fsSL https://get.docker.com | sudo sh
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx Full'
sudo ufw enable
```

## 2. Copy the project and configure it

Push this folder to a Git repository and clone it, or copy it with `scp`/`rsync`
(leave out `.venv`, `.web` and `.states`).

```bash
cd /opt/portfolio
cp .env.example .env
python3 -c "import secrets; print(secrets.token_hex(32))"   # paste into .env
nano .env        # SITE_URL=https://example.com, REFLEX_SECRET_KEY, SMTP_*
chmod 600 .env
```

## 3. Build and start

```bash
sudo docker compose up -d --build
sudo docker compose ps          # both services should become "healthy"
curl -I http://127.0.0.1:8080/
```

The first build downloads the frontend tooling and takes a few minutes. Give the
server at least 2 GB of RAM (or add swap) for the build.

## 4. Nginx and HTTPS

```bash
sudo cp deploy/nginx/host-site.conf /etc/nginx/sites-available/portfolio
sudo sed -i 's/example\.com/YOURDOMAIN/g' /etc/nginx/sites-available/portfolio
sudo ln -s /etc/nginx/sites-available/portfolio /etc/nginx/sites-enabled/portfolio
sudo nginx -t && sudo systemctl reload nginx
sudo certbot --nginx -d YOURDOMAIN -d www.YOURDOMAIN --redirect
sudo certbot renew --dry-run
```

`SITE_URL` must be the exact address visitors use (with or without `www`), because
the backend only accepts connections from that origin. Redirect the other form to
it in Nginx.

After HTTPS works, you can add HSTS to the Certbot-created `server` block:

```nginx
add_header Strict-Transport-Security "max-age=31536000" always;
```

## Operations

```bash
sudo docker compose logs -f backend      # application and contact-form logs
sudo docker compose up -d --build        # apply updates or a changed .env
sudo docker compose restart
sudo docker compose down
```

Containers restart automatically, run as non-root users with all capabilities
dropped, and rotate their own logs.

## Checks after deploying

- `https://example.com/`, one `/work/...` page and a made-up address (404 page).
- `https://example.com/robots.txt` and `/sitemap.xml` show your domain.
- Open the mobile menu and toggle the theme (this uses the `/_event` websocket).
- Send one real message through the contact form and confirm it arrives.

## Trying the containers without a domain

Set `SITE_URL=http://localhost:8080` and a secret key in `.env`, set
`REFLEX_TRUSTED_PROXY_HOPS=1`, run `docker compose up -d --build`, then open
http://localhost:8080.

---

# Deploying to Vercel

Vercel builds `Dockerfile.vercel` and runs it as one container that serves both
the pages and the Reflex websocket. Without that file the build fails with
`PYTHON_ENTRYPOINT_NOT_FOUND`.

1. Commit and push `Dockerfile.vercel`.
2. In the Vercel project, set the Framework Preset to **Container** if it is not
   already, and leave Fluid compute on (websockets need it).
3. Add the environment variable `REFLEX_SECRET_KEY` (at least 32 random bytes).
   Add the `SMTP_*` variables if you want the contact form.
4. Deploy. Then put your real address in the two `ARG SITE_URL=` lines of
   `Dockerfile.vercel`, commit and push again, so canonical links and the sitemap
   are correct.

Differences from the VPS setup:

- A websocket is closed at the function's maximum duration and reconnects; an
  idle site may start slowly on the next visit.
- The contact form's rate limit is per running instance, so it is weaker.
- The security headers in `deploy/nginx/` are not applied.
