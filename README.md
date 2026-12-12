# Nirmal Thapa — portfolio website

A single-page portfolio built with Django, HTML, CSS and JavaScript.
Light theme by default, dark theme on request (the choice is remembered).

- No database, no logins, no forms. Contact buttons open the visitor's own
  email app with the subject filled in (`mailto:` links).
- All text lives in one file: `main/data.py`.
- Fonts (Fraunces, Hanken Grotesk) are bundled, so the site does not
  depend on Google Fonts.

## Run it on your computer

```bash
python3 -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

Open http://127.0.0.1:8000

(`DJANGO_DEBUG` is off by default. The site still runs locally because
WhiteNoise serves the static files directly.)

## Deploy on Vercel

You need a free GitHub account and a free Vercel account.

### 1. Put the project on GitHub

1. Create a new empty repository on github.com (for example `nirmal-thapa-portfolio`).
2. In this folder run:

```bash
git init
git add .
git commit -m "Nirmal Thapa portfolio"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/nirmal-thapa-portfolio.git
git push -u origin main
```

(No command line? On the new repository page choose "uploading an existing file"
and drag in everything inside this folder, including the `main` and `portfolio` folders.)

### 2. Import it into Vercel

1. Go to https://vercel.com/new and sign in with GitHub.
2. Choose the repository and click **Import**.
3. Leave every setting as it is. `vercel.json` already tells Vercel how to build
   the site. **Framework Preset**: Other. **Build and Output settings**: leave empty.
4. Click **Deploy**. It takes about a minute.
5. Vercel gives you an address like `nirmal-thapa-portfolio.vercel.app`.

No environment variables are required.

### 3. Optional: use your own domain

1. In Vercel open the project, then **Settings → Domains → Add**.
2. Follow the DNS instructions Vercel shows for your domain.
3. Add the domain in **Settings → Environment Variables**:
   - Name: `DJANGO_ALLOWED_HOSTS`
   - Value: `www.yourdomain.com,yourdomain.com`
4. Open **Deployments**, click the three dots on the latest one and choose **Redeploy**.

### 4. Updating the site later

Edit the file, commit and push to GitHub. Vercel redeploys automatically.

- Change text, dates or the email address: `main/data.py`
- Change colours or spacing: `main/static/main/css/style.css` (colours are at the top)
- Replace the photo: `main/static/main/images/nirmal-1200.webp` (1200 px wide, near-square portrait)
  and `nirmal-700.webp` (700 px wide, same crop)
- Remove the "Designed and built by" line in the footer: set `BUILDER_CREDIT = None` in `main/data.py`
- After editing CSS or JavaScript, raise the `?v=1` number in
  `main/templates/main/base.html` so visitors' browsers load the new file.

## If something goes wrong

- **Build fails on Python version**: Django 6 needs Python 3.12 or newer. In Vercel
  open **Settings → General → Node.js/Python version** (or add a `.python-version`
  file containing `3.12`) and redeploy.
- **Page shows without styles**: open **Deployments → the latest → Build Logs** and check
  that `collectstatic` ran. The static route in `vercel.json` expects the `staticfiles`
  folder to be produced by `build_files.sh`.
- **"DisallowedHost" error on a custom domain**: add the domain to `DJANGO_ALLOWED_HOSTS` (step 3).
