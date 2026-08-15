# Capstone Task Reports (18-28)

All evidence for the remaining tasks of the Full-stack Capstone project lives in
this `reports/` folder.

| Task | Deliverable | File | Status |
|------|-------------|------|--------|
| 18 | Dealers after login (Review Dealer + username) | `get_dealers_loggedin.png` | ✅ |
| 19 | Dealers filtered by State (Kansas) | `dealersbystate.png` | ✅ |
| 20 | Selected dealer details + reviews | `dealer_id_reviews.png` | ✅ |
| 21 | Post Review page with review details before submit | `dealership_review_submission.png` | ✅ |
| 22 | Posted review displayed | `added_review.png` | ✅ |
| 23 | GitHub Actions CI/CD output | `CICD.txt` | ✅ |
| 24 | Deployment URL | `deploymentURL.txt` | ✅ |
| 25 | Deployed landing page | `deployed_landingpage.png` | ✅ |
| 26 | Deployed logged-in page (username testuser) | `deployed_loggedin.png` | ✅ |
| 27 | Deployed dealer detail | `deployed_dealer_detail.png` | ✅ |
| 28 | Deployed review display | `deployed_add_review.png` | ✅ |

## Deployment approach (Tasks 24-28)

The app is a **Django + Node + MongoDB + Flask** stack. GitHub Pages (a static
host) cannot run that backend, so the full-stack deployment was published
through a **public free tunnel** exposing the live local stack:

- **Deployment URL:** `https://odd-drinks-bet.loca.lt/` (saved in `deploymentURL.txt`)
- The tunnel routes to the running Django (port 8000) which proxies to the Node
  dealer API (3030), MongoDB, and Flask sentiment service (5050) — so all
  deployed screenshots show **live data from the real backend**, not static
  mockups.

## Fixes performed to make tasks 18-22 work (verified on the running stack)
- `src/App.js`: registered `login`, `register`, `dealers`, `dealer/:id`,
  `postreview/:id` (previously only `/login` existed -> blank pages).
- `djangoproj/urls.py`: serve `/favicon.ico`, `/logo192.png`, `/logo512.png`,
  `/manifest.json`, `/robots.txt` (previously 404).
- `djangoapp/populate.py`: load 5 makes / 214 models (was a no-op, which had
  blocked the Post Review car dropdown).
- `djangoapp/settings.py`: `ALLOWED_HOSTS=['*']`.
- `djangoapp/restapis.py`: load `.env` from its own directory so backend URLs
  resolve regardless of cwd.
