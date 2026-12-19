# Shekel Tracker

A household grocery spending tracker for Hebrew receipts. It runs on a Raspberry Pi 5 with a single Flask service and a local SQLite database. The iPhone-friendly web interface works in Hebrew (right to left) and English.

Add a receipt by taking a photo, selecting one from your library, or entering the items manually. For each item, enter the number of pieces or the actual weight in kilograms. If the receipt prints a price per piece or kilogram, record it separately from the **line total before the line discount**. For example, four pieces at ₪3.50 each have a printed price of ₪3.50 and a line total of ₪14. A 0.750 kg purchase priced at ₪20 per kilogram has a line total of ₪15. Enter receipt-wide discounts separately from line discounts. A total mismatch appears in yellow during review and is recorded as a separate adjustment when you save. Price history shows the printed rate when available and the effective rate after the line discount, before receipt-wide discounts. Older receipts can have an unspecified unit and no printed rate.

The Overview groups spending by month, category, and supermarket. Receipts shows the saved details. Products lets you search previously purchased names and view prices across stores and dates. The tracker groups names using Unicode normalization, whitespace and punctuation cleanup, and case folding. It retains the original receipt wording and remembers the category of each normalized product.

The receipt review also accepts the store address and phone, receipt and tax invoice numbers, purchase time, cashier, printed subtotal, VAT, total savings, amount tendered, and cash change. Add a payment row for each tender on a split payment. The scanner fills these optional fields when it can read them, and the saved receipt shows them separately from the totals used in spending reports. Payment rows record the method and amount.

## Develop locally

Use Python 3.12. From the checkout:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/flask --app shekel run --host 127.0.0.1 --port 8765
```

Open `http://127.0.0.1:8765`. The development database is created under `data/`. Manual receipt entry, reporting and price history work without an OCR API key. Use `SHEKEL_DATABASE` to point at a different database. Keep unauthenticated development on loopback.

## Configure receipt scanning

Open **Settings** to choose the scanning model, language, and appearance. Mistral OCR 4.1 is the default. Set the API key for whichever providers you want to use in the existing `.env` for local Docker Compose or `/srv/shekel/tracker.env` on the Pi. For direct Flask development, supply the keys in the process environment. Keep API keys out of Git, logs, and client-side code. Run `docker compose up -d --wait` after updating the local Compose environment file.

- `MISTRAL_API_KEY` enables [Mistral OCR 4.1](https://docs.mistral.ai/studio/document-processing). Create it in [Mistral Studio](https://docs.mistral.ai/getting-started/quickstarts/studio/activate-and-generate-api-key).
- `GEMINI_API_KEY` enables [Gemini 4 Neon and Hydrogen](https://aistudio.google.com/docs/choosing-a-model). Create it in [Google AI Studio](https://aistudio.google.com/docs/api-key). Neon requires the paid Gemini API tier. Hydrogen is available on free and paid API tiers.

- OpenCV reduces shadows and noise, enhances local contrast, looks for receipt corners, corrects perspective, and estimates rotation. iPhone JPEG and HEIC are supported alongside PNG and WebP. Photograph the whole receipt in even light for best results.
- The selected provider receives a prepared image and a JSON schema for the merchant, purchase date, product lines, quantities, prices, discounts, and total. Gemini uses a higher-resolution color photo and a separate transcription request to check item names and rows. Mistral also checks structured items against the OCR text when that text yields a complete item list. If rows cannot be confirmed, the review screen asks you to compare the draft with the receipt. Both Gemini requests use the selected model and count toward its API usage.
- Shekel Tracker strips photo metadata during preprocessing and saves only the reviewed receipt data on the server. Google requests use `store: false` for the Gemini Interactions API. The review form and a small photo preview stay temporarily in the browser tab so you can refresh and continue. Manual entry remains available if a scan times out, the API is rate-limited, or billing blocks requests.
- Provider adapters live in `shekel/ocr.py` and use the existing `requests` dependency. Each implements `extract(jpeg_bytes)` and returns the same editable draft, with money in shekels and date in ISO format. An adapter can also implement `extract_pages(pages)` for the long-receipt retry. The Flask `OCR_PROVIDER` setting can override the default provider factory.

## Deploy on Raspberry Pi 5

Use 64-bit Raspberry Pi OS or another 64-bit Debian-based OS, Docker Engine with Compose v2, and a private Tailscale network. Set up Git and keep your checkout separate from persistent state. An SSD is preferable for long-term database storage.

Run these commands on the Pi from the checkout as the deployment user. This account needs access to Docker. Docker access grants administrative control of the Pi, so use a dedicated trusted host and keep the deployment repository private.

```sh
sudo install -d -m 0750 -o "$(id -u)" -g "$(id -g)" /srv/shekel
sudo install -d -m 0700 -o 10001 -g 10001 /srv/shekel/data /srv/shekel/backups
umask 077
cp -n .env.example /srv/shekel/tracker.env
chmod 600 /srv/shekel/tracker.env
```

Edit `/srv/shekel/tracker.env` with a random unique password at least 16 characters long (for example, generate one with `openssl rand -hex 24`). Add `MISTRAL_API_KEY` or `GEMINI_API_KEY` for the scanning providers you use. Compose requires authentication and binds its HTTP port to Pi loopback.

```sh
bash deploy/pi-release.sh "$(git rev-parse HEAD)"
curl --fail http://127.0.0.1:8765/healthz
sudo tailscale serve --bg http://127.0.0.1:8765
tailscale serve status
```

Enable HTTPS certificates for the tailnet when prompted. Limit access to the Pi using your tailnet policy. Use Tailscale **Serve** for private access, and leave the Pi's router ports closed. The app prompts for the username and password from `tracker.env` over HTTPS. On the iPhone, join the same tailnet, open that HTTPS address in Safari, and choose **Share → Add to Home Screen**. Receipt data is kept out of the offline cache and the installed app needs a connection to the Pi.

## GitHub Actions

The workflow tests Python and builds the container on hosted x86-64 and ARM64 runners. A successful push to `main` then deploys on a repository-scoped ARM64 runner on the Pi.

1. Keep the GitHub repository private. Protect `main` and restrict the `raspberry-pi` Actions environment to that branch. Restrict who can change workflows and who can access the Pi runner.
2. Under the repository's **Settings → Actions → Runners**, register a Linux ARM64 runner on the Pi with the custom label `shekel-pi`. Run it as a service under the deployment account used above. Keep the runtime configuration on the Pi.
3. Push the initial commit to `main`. The workflow builds the commit-tagged image, takes a SQLite backup if the existing service is running, switches the container, waits for health, and restores the previous image if startup fails. Keep the previous local release image available for rollback.

Only the deployment job uses the Pi runner. Pull requests run checks on GitHub-hosted runners. The database and backups live under `/srv/shekel` outside the Git checkout and container filesystem.

## Back up and restore

The release script takes a pre-deployment backup. Take periodic backups even when the code has not changed:

```sh
export SHEKEL_CONFIG=/srv/shekel/tracker.env
export SHEKEL_IMAGE="$(cat /srv/shekel/active-image)"
docker compose --project-name shekel-tracker exec -T tracker \
  flask --app shekel backup "/backups/manual-$(date -u +%Y%m%dT%H%M%SZ).sqlite3"
```

Backups use SQLite's online backup API and pass an integrity check. Copy them to a private, encrypted off-device destination and keep multiple versions. To restore, stop the service with `docker compose --project-name shekel-tracker stop tracker`. Move the current database and any `-wal` or `-shm` sidecars together to a separate protected directory. Install the chosen backup as `/srv/shekel/data/shekel.sqlite3` with owner/group `10001:10001` and mode `0600`. Restart with `docker compose --project-name shekel-tracker up -d --no-build --wait` and verify the latest expected receipt in the application. Keep `SHEKEL_CONFIG` and `SHEKEL_IMAGE` exported for these commands.
