# Nirmal Thapa — portfolio website

A single-page portfolio built with Django, HTML, CSS and JavaScript.
Light theme by default, dark theme on request (the choice is remembered).

**Everything on the page can be edited from a password-protected admin area,
with no code.** Changes appear on the live site the moment you press Save.

- Contact buttons open the visitor's own email app (`mailto:` links). There is no contact form.
- Content is stored in a small free Postgres database (Neon).
- If no database is connected, the site shows the built-in starting content in
  `main/data.py`, so it never goes blank.

---

# Part 1. Put the site online with the editor switched on

You need three free accounts: GitHub, Vercel and Neon. Allow about 20 minutes.

## Step 1. Put the code on GitHub

1. On github.com click **+ → New repository**. Name it `nirmal-thapa-portfolio`, choose **Private**,
   leave README / .gitignore / license **unticked**, click **Create repository**.
2. In Terminal, inside this project folder (the one containing `manage.py`):

```bash
git init
git add .
git commit -m "Nirmal Thapa portfolio"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/nirmal-thapa-portfolio.git
git push -u origin main
```

## Step 2. Create the free database (Neon)

1. Go to https://neon.tech and sign up (the "Continue with GitHub" button is quickest).
2. Click **Create project**. Name it `nirmal-portfolio`. Choose the region closest to Nepal
   (Singapore is a good choice). Click **Create**.
3. On the project page click **Connect**. Make sure **Pooled connection** is ticked.
4. Copy the connection string. It looks like
   `postgresql://user:password@ep-something-pooler.ap-southeast-1.aws.neon.tech/neondb?sslmode=require`
   Keep it private: anyone with it can read and change the content.

## Step 3. Import the project into Vercel

1. Go to https://vercel.com/new, sign in with GitHub and **Import** the repository.
2. **Application Preset**: choose **Other**. Leave Root Directory, Build Command,
   Output Directory and Install Command alone (`vercel.json` handles them).
3. Open **Environment Variables** and add these one by one (Key, then Value, then **Add**):

| Key | Value |
| --- | --- |
| `DATABASE_URL` | the Neon connection string from Step 2 |
| `DJANGO_SECRET_KEY` | a long random string, 50+ characters. Create one with `python3 -c "import secrets; print(secrets.token_urlsafe(60))"` |
| `ADMIN_USERNAME` | the login name, for example `nirmal` |
| `ADMIN_PASSWORD` | a long password you will remember (12+ characters, not used anywhere else) |
| `ADMIN_EMAIL` | `nirmal.thapa@islingtoncollege.edu.np` |
| `ADMIN_PATH` | optional. A secret address for the admin, for example `nt-editor-4821/` (default: `edit-portfolio/`) |

4. Click **Deploy** and wait about two minutes.

During the build the site creates its database tables, fills them with the current
content, and creates the admin login. You do not have to run anything yourself.

## Step 4. Log in and edit

1. Open `https://YOUR-SITE.vercel.app/edit-portfolio/` (or the `ADMIN_PATH` you chose).
2. Log in with `ADMIN_USERNAME` and `ADMIN_PASSWORD`.
3. Click **Change password** (top right) and set the real password.
   After that you may delete `ADMIN_PASSWORD` from Vercel (Settings → Environment Variables).
   The deploy never overwrites an existing password.

---

# Part 2. How to edit things

Open the admin page. Each box on the list is one part of the site:

| Admin section | What it controls |
| --- | --- |
| **Profile and headings** | Name, job title, introduction (put `*stars*` around a phrase to highlight it), email, LinkedIn, **photo upload**, section headings, number labels, footer credit |
| **Career chapters** | The big headings on the timeline, for example Software, Retail, Education |
| **Work experience** | Each organisation card on the timeline. Open one to edit it. Under **Roles** you add job titles and bullet points (one per line). Tick **Current role** for the gold tag |
| **Education** | Degrees. Press **Add** for each new one |
| **Certifications** | Certificates, one per entry |
| **Achievements** | Awards and recognitions. The Achievements section appears on the site as soon as you add the first one |
| **Top skills** | The three skill cards (with an icon) |
| **Scrolling skills** | The slow-moving skills row under the photo |
| **Highlights under the introduction** | The three short lines under the introduction |
| **Floating cards by the photo** | The two cards over the photo (the first two are used) |
| **Contact topics** | The three buttons in the contact box, with the email subject and starting message for each |

Common jobs:

- **Add a new job:** Work experience → **Add work experience** → pick the chapter, type the
  organisation and dates, fill in the first role, use **Add another Role** for more, **Save**.
  If it belongs to a new chapter, add it first under Career chapters.
- **Add an achievement:** Achievements → **Add achievement** → fill in → **Save**.
- **Change the order:** every list has a **Position** number. Smaller numbers come first.
  Use gaps like 10, 20, 30. On list pages you can edit the numbers and press **Save**.
- **Remove something:** open it and press **Delete** at the bottom left.
- **Change the photo:** Profile and headings → **Upload a new photo** → **Save**.
  Use a JPG/PNG under 4 MB (a server limit). It is cropped to the portrait frame
  automatically, keeping the face near the top. Use a portrait where the face is in the upper half.
- **Check the result:** press **View site** (top right).

The numbers strip (Industries, Organisations, Roles held) counts your entries by itself.
The first number counts years since **Year of first job** and rises every January.

---

# Part 3. Good to know

- **Security:** the admin address is not the usual `/admin`, and the login is protected by a
  password and a signed session cookie that lasts 12 hours. Use a strong, unique password.
  Never share the Neon connection string.
- **Neon free plan:** the database sleeps after a few minutes with no visitors, so the very
  first visit afterwards can take about a second longer. This is normal.
- **Backups:** Neon keeps a short history on the free plan. To keep your own copy, press
  **Export** on Neon's dashboard now and then, or ask for help setting up a regular export.
- **Custom domain:** Vercel → project → Settings → Domains → Add. Follow the DNS instructions,
  then add the domain to the `DJANGO_ALLOWED_HOSTS` variable (comma separated) and **Redeploy**.
- **Changing the design or code later:** edit the files, then
  `git add . && git commit -m "Update" && git push`. Vercel redeploys on its own.
  Raise the `?v=` number in `main/templates/main/base.html` after changing CSS or JavaScript.

# If something goes wrong

- **Site loads but admin says "Page not found":** check the address matches `ADMIN_PATH`
  (include the trailing slash) and that `DATABASE_URL` is set, then Redeploy.
- **Build log says "Set DJANGO_SECRET_KEY":** add that variable and Redeploy.
- **Login fails:** the account is only created if the username did not exist. Check
  `ADMIN_USERNAME` / `ADMIN_PASSWORD` for typos, Redeploy, and look in the build log for
  "Admin '…' created". If you forgot the password, in Terminal run
  `DATABASE_URL="your-neon-string" python3 manage.py changepassword YOUR-USERNAME` (after `pip install -r requirements.txt`).
- **Site shows the original content after an edit:** the database is not connected
  (the site is using its built-in copy). Check `DATABASE_URL` and the build log for
  migration errors, then Redeploy.
- **Photo upload says "could not be read":** try a JPG or PNG under 4 MB.
- **Build fails on Python version:** Django 6 needs Python 3.12 or newer. Add a
  `.python-version` file containing `3.12` and redeploy.

---

# Optional: run it on your own computer

```bash
python3 -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate            # creates a local test database (db.sqlite3)
python manage.py createsuperuser    # choose a login for the admin
python manage.py runserver
```

Open http://127.0.0.1:8000 for the site and http://127.0.0.1:8000/edit-portfolio/ for the editor.
Local edits go to the local `db.sqlite3` file, not to the live site.
To work against the live database instead, run the commands with
`DATABASE_URL="your-neon-string"` in front.
