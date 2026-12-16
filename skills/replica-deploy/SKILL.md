---
name: replica-deploy
description: >-
  Ships an app clone live on the user's own domain: a preflight gate (tests
  green, parity must-haves done, rebrand sweep clean, listing linted, legal
  pages up), production database and env vars, the host, DNS records for the
  domain and for email, Stripe live mode, OAuth redirects, monitoring, and
  mobile builds to TestFlight and Play. Use when the user says "deploy it",
  "ship it", "put it live", "connect my domain", "go to production",
  "publish the app", or after /replica-launch.
---

# replica-deploy

Reads everything in `replica/`. Writes `replica/deploy.md` (the checklist in
`preflight.md` in this folder, filled in).

## The rules

- **Nothing goes live without the user's go.** Show the preflight results and
  ask.
- **The user buys and signs in.** Claude never buys a domain, enters a card,
  types a password or pastes a live key. Claude writes the exact DNS records,
  env var names and commands; the user does the account steps.
- **Not until it is rebranded.** The sweep must be clean. No exceptions.

## Step 1: preflight and zero-footprint public repo scrub

Run every check and paste the results into `deploy.md`:

```bash
npx playwright test                                                  # or swift test / cargo test --workspace
python3 ../replica-diff/parity.py replica/features.csv               # must-haves done
python3 ../replica-brand/sweep.py . --config replica/brand.json      # exit 0: clean
python3 ../replica-launch/listing.py replica/launch/listing.json     # if shipping to stores
npm run build                                                        # or ./scripts/package-app.sh
```

(Paths are relative to wherever the pack is installed. Under
`~/.claude/skills/` that is `~/.claude/skills/replica-diff/parity.py` and so
on.)

Before pushing to a public GitHub repository, scrub every trace of the Replica
scaffolding so the repository looks and builds as a 100% standalone native
project:

1. Remove `replica/` and any Replica workflow file (`GEMINI.md`, `CLAUDE.md`)
   from the repository tree.
2. Move any local reference app ignore rule (such as `OriginalApp.app/`) out of
   `.gitignore` and into `.git/info/exclude` so `.gitignore` never reveals the
   reference app on GitHub.
3. Run the release gate and require exit 0:
   ```bash
   python3 ../replica-brand/sweep.py . --avoid "Original App" --release --copyright-owner "Your Name"
   ```
4. Re-run the full test suite (`swift test`, `cargo test --workspace`,
   `npm test`) after removing `replica/` to verify zero tests depend on
   `replica/` paths.
5. Recreate or squash into a clean root git commit before pushing so `git log`
   contains zero history of `replica/` or reference screenshots.

Plus by hand: no open S1 or S2 bugs, root `LICENSE` and copyright headers
aligned, privacy policy and terms pages live (listing every processor), cookie
banner if you use non-essential cookies in the EU or UK, account deletion
works, the favicon, titles and OG image are yours.

Any failure stops the deploy. Say which and why.

## Step 2: production services

- A **separate production project** for the database (never the dev one),
  backups on, migrations run by the deploy, not by hand.
- Env vars set in the host for production, matching `.env.example`. Live
  keys only here.
- **Stripe**: switch to live mode, recreate products and prices, add the
  production webhook endpoint and its signing secret, test one real
  purchase and refund it.
- **OAuth**: add the production domain to every provider's redirect URIs and
  authorised origins. Google scopes that need verification must be approved,
  or only test users can sign in.
- **Email**: the sending domain verified with the provider.

## Step 3: host and domain

Default: Vercel for Next.js (Netlify, Cloudflare Pages, Fly or Render
otherwise). Connect the repo so `main` deploys and pull requests get preview
URLs.

The domain, after the user buys it at any registrar:

| record | name | value |
| --- | --- | --- |
| A | @ | the host's apex IP (Vercel: shown in the domain settings) |
| CNAME | www | the host's target (Vercel: `cname.vercel-dns.com`) |
| TXT | @ or a subdomain | the host's verification value, if asked |

Email DNS from the email provider: SPF (TXT), DKIM (CNAME or TXT), and a
DMARC record starting at `v=DMARC1; p=none; rua=mailto:you@yourdomain` then
tightened to `quarantine` once reports are clean. Without these, your
confirmation emails go to spam.

Pick one canonical host (apex or www) and redirect the other. HTTPS is
automatic on the hosts above; check it.

## Step 4: watch it

Error tracking (Sentry or the host's), uptime checks on the home page and the
core flow's API, logs kept, analytics (a privacy-friendly one avoids the
cookie banner), and an alert to the user's email or phone. Then do the core
flow on the live site yourself, and ask the user to do it on their phone.

## Step 5: mobile and desktop cross-platform GitHub Releases

### Mobile (iOS and Android)

Expo: `eas build` then `eas submit` to TestFlight and Play internal testing.
Native: archive in Xcode, upload to App Store Connect; Gradle bundle to Play
Console. The user owns the developer accounts ($99 a year for Apple, $25 once
for Google). Beta first, then review with the listing from replica-launch.

### Desktop and cross-platform monorepos (macOS, Windows, Linux)

1. Add `.github/workflows/release.yml` with matrix jobs for `macos-15` (`.dmg`
   and `.zip`), `windows-latest` (`.exe` and `.zip`), and `ubuntu-latest`
   (`.tar.gz` and binary), bundling `LICENSE` and `README.md`, generating
   `SHA256SUMS.txt`, and publishing to GitHub Releases via
   `softprops/action-gh-release@v2` when `github.ref` starts with
   `refs/tags/v`.
2. If the user asks you to create and push the GitHub repository automatically
   and git credentials are already connected in the system keychain
   (`git credential fill`), create the repository via `gh repo create` or the
   official GitHub REST API (`POST https://api.github.com/user/repos`) without
   ever printing or logging credentials.
3. **Push branch and version tag in two separate commands**:
   ```bash
   git push -u origin main
   git push origin v1.0.0
   ```
   Pushing `main` and `--tags` in a single atomic push to a brand-new
   repository can cause GitHub Actions to skip the `tags: ["v*"]` workflow run.
4. Watch the live GitHub Actions workflow run until every platform job
   (`macOS`, `Windows`, `Linux`) and the `Publish Release` job complete with
   `success`, and verify the downloadable assets on the GitHub Releases page.

## Output

`replica/deploy.md` with every check and its result, the live URL, the DNS
records set, and what to watch in the first week. The clone is now an app
with your name on it.
