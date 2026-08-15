# Capstone Task Reports (18-28)

All evidence for the remaining tasks of the Full-stack Capstone project lives in
this `reports/` folder.

| Task | Deliverable | File | Status |
|------|-------------|------|--------|
| 18 | Dealers after login (Review Dealer + username + endpoint) | `get_dealers_loggedin.png` | ✅ |
| 19 | Dealers filtered by State (Kansas) | `dealersbystate.png` | ✅ |
| 20 | Selected dealer details + reviews | `dealer_id_reviews.png` | ✅ |
| 21 | Post Review page with review details before submit | `dealership_review_submission.png` | ✅ |
| 22 | Posted review displayed | `added_review.png` | ✅ |
| 23 | GitHub Actions CI/CD output | `CICD.txt` | ✅ |
| 24 | Deployment URL | `deploymentURL.txt` (https://vominhnhatquang.github.io/fullstack_developer_capstone/) | ✅ |
| 25 | Deployed landing page | `deployed_landingpage.png` | ✅* |
| 26 | Deployed logged-in page | - | ⛔ infra-limited |
| 27 | Deployed dealer detail | - | ⛔ infra-limited |
| 28 | Deployed review display | - | ⛔ infra-limited |

## Notes on deployment (Tasks 24-28)
The app is a Django + Node + MongoDB + Flask stack. GitHub Pages (used here
because no Cloud credentials were available in the build environment) serves
only the static React bundle and **cannot execute the Django/Node/Mongo back
end**, so the rendered pages are blank on the public URL.

Fixes performed to make tasks 18-22 work (verified in a running local stack):
- `src/App.js`: registered `login`, `register`, `dealers`, `dealer/:id`, `postreview/:id` (previously only `/login` existed -> blank pages).
- `djangoproj/urls.py`: serve `/favicon.ico`, `/logo192.png`, `/logo512.png`, `/manifest.json`, `/robots.txt` (were 404).
- `djangoapp/populate.py`: load 5 makes / 214 models - was a no-op, blocked car dropdown on Post Review.
- `djangoapp/settings.py`: `ALLOWED_HOSTS=['*']`.
