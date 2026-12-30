# Shekel Tracker

A household grocery spending tracker for Hebrew receipts. It runs on a Raspberry Pi 5 with a single Flask service and a local SQLite database. The iPhone-friendly web interface works in Hebrew (right to left) and English.

Add a receipt by taking a photo, selecting one from your library, or entering the items manually. For each item, enter the number of pieces or the actual weight in kilograms. If the receipt prints a price per piece or kilogram, record it separately from the **line total before the line discount**. For example, four pieces at ₪3.50 each have a printed price of ₪3.50 and a line total of ₪14. A 0.750 kg purchase priced at ₪20 per kilogram has a line total of ₪15. Enter receipt-wide discounts separately from line discounts. A total mismatch appears in yellow during review and is recorded as a separate adjustment when you save. Price history shows the printed rate when available and the effective rate after the line discount, before receipt-wide discounts. Older receipts can have an unspecified unit and no printed rate.

Use **Overview** to compare the selected month with another month. The spending chart offers 6 months, 1 year, 2 years, and 5 years ending with the selected month, plus **All time** for the full receipt history. The tracker remembers your chart range in your browser. Select a point to see its spending and trip count. Gaps mark months with no saved receipts. Under **Monthly budgets**, choose **Set budget limits** or **Edit budget limits** to open the editor for the selected month. Enter an overall limit and add the categories you want to budget for. The tracker shows an approaching-limit alert at 80%, an at-limit alert at 100%, and an over-limit alert above 100%. The overall budget uses receipt totals. Category budgets use line totals after item discounts, with receipt-wide discounts and adjustments shown separately from the six grocery categories. Expand a category in the spending chart to see what it includes. On first startup after the category update, saved receipts and product categories are regrouped automatically. Monthly limits that map to the same category are added together. Products with unclear names and no recognized category go to Pantry, bakery & prepared foods. The comparison panels remember whether they were open in your browser.

Use **Products** to search by a previously purchased name or barcode. Matching global barcodes group purchases across stores. Purchases with missing or store-specific codes use exact normalized names, including common Hebrew measurement abbreviations. When several global barcodes share a name, use **Link products** to confirm which belong together. Use that same action to link alternate receipt names or remove a saved link. The tracker applies links to comparisons across existing and future receipts while retaining the original receipt wording and categories.

**Possible product matches** flags similar receipt names in Products. Choose **Review match** to compare the items before linking them, or **Dismiss** to hide the suggestion. When confirming a link, choose which name appears in Products. Adding another version lets you choose from the names in both groups.

Turn on **Compare supermarkets** to find products purchased at two or more stores. Each product shows its store and purchase counts. Open a product to see each store’s latest price and how it changed from the previous purchase in the same unit. A saved receipt updates the price comparison. The comparison also highlights the best latest price for each known unit and shows the date of a lower historical price when one was recorded.

Use **Shopping list** to plan the next trip. Select a product from your receipts to use its price history, or type a name to keep an unmatched item on the list. Set quantities in pieces or kilograms and check off anything you have already bought. The cheapest basket can split items across stores. The store ranking also shows every store's one-stop total or partial subtotal and identifies the items it couldn't price.

Estimates use the weighted median of all daily prices paid for the same product, store, and unit, after item discounts. Older observations lose half their weight every 30 days. If the latest receipt price is more than 60 days old, the app shows it for reference and leaves it outside the recommendation. Expand a store to see the latest price, observed range, and dated price changes. Stock, current shelf prices, and travel costs are outside the estimate.

Use **Add receipt → Import PDF or email** to upload a PDF or a saved .eml file. You can also paste the receipt email text. An email can contain the receipt in its body or one attached PDF or image. Download and import attachments individually if an email contains several. Review the extracted details before saving. Scans and digital imports warn during review when the source or receipt details match a saved receipt. Choose **Save as a separate receipt** only if you intend to keep both. Shekel Tracker stores the reviewed receipt and a fingerprint of the source.

When Mistral is selected, the tracker uses Mistral OCR for PDFs and Mistral Chat Completions for email text. [Mistral Chat Completions documentation](https://docs.mistral.ai/inference/conversations/chat-completion)

Under **Settings → Price alerts**, choose which directions to watch, the minimum percentage change, and the minimum number of purchases within 90 days. By default, the tracker watches for increases and decreases of at least 10% once a product has been bought three times at the same supermarket in the same unit. New alerts appear in the app after a qualifying receipt is saved. Open an alert from the Overview to see the product’s price history.

**Receipts** shows the full receipt history grouped by month. Use **This month** for a quick filter, **Choose month** to jump to another month, or **All dates** to return to the complete history. **Recent receipts** on the Overview shows the five most recently saved receipts across all dates. Spending and budgets use the month selected on the Overview.

To remove a receipt, open its details and choose **Delete receipt**. Confirm to remove the receipt, its details, and its item purchases from the tracker. Spending totals, budget progress, and product price history update from the remaining receipts.

To reset the active tracker, go to **Settings → Tracker data → Delete all data**. Confirm to delete all saved receipts, products, price history, and budgets and restore the default display and scan settings.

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

Open **Settings** to choose the scanning model, language, and appearance. These preferences are stored on the server and shared by devices using the same Shekel Tracker instance. Reload the app on another device to see the current preferences. Mistral OCR 4.1 is the default. Set the API key for whichever providers you want to use in the project's `.env`. For direct Flask development, supply the keys in the process environment. Keep API keys out of Git, logs, and client-side code. Run `docker compose up -d --wait` after updating `.env`.

- `MISTRAL_API_KEY` enables [Mistral OCR 4.1](https://docs.mistral.ai/studio/document-processing). Create it in [Mistral Studio](https://docs.mistral.ai/getting-started/quickstarts/studio/activate-and-generate-api-key).
- `GEMINI_API_KEY` enables [Gemini 4 Neon and Hydrogen](https://aistudio.google.com/docs/choosing-a-model). Create it in [Google AI Studio](https://aistudio.google.com/docs/api-key). Neon requires the paid Gemini API tier. Hydrogen is available on free and paid API tiers.

- OpenCV reduces shadows and noise, enhances local contrast, looks for receipt corners, corrects perspective, and estimates rotation. iPhone JPEG and HEIC are supported alongside PNG and WebP. Photograph the whole receipt in even light for best results.
- The selected provider receives a prepared image and a JSON schema for the merchant, purchase date, product lines, quantities, prices, discounts, and total. Gemini uses a higher-resolution color photo and a separate transcription request to check item names and rows. Mistral also checks structured items against the OCR text when that text yields a complete item list. If rows cannot be confirmed, the review screen asks you to compare the draft with the receipt. Both Gemini requests use the selected model and count toward its API usage.
- Shekel Tracker strips photo metadata during preprocessing. When you save a receipt with a photo, it stores an optimized JPEG up to 3,200 pixels on the longest side in SQLite. Open the saved receipt to view or zoom into the photo. You can attach or replace a photo when editing a receipt. Google requests use `store: false` for the Gemini Interactions API. The review form and photo preview stay temporarily in the browser tab. Manual entry remains available if a scan times out, the API is rate-limited, or billing blocks requests.
- Provider adapters live in `shekel/ocr.py` and use the existing `requests` dependency. Each implements `extract(jpeg_bytes)` and returns the same editable draft, with money in shekels and date in ISO format. An adapter can also implement `extract_pages(pages)` for the long-receipt retry. The Flask `OCR_PROVIDER` setting can override the default provider factory.

## Deploy on Raspberry Pi 5

Use 64-bit Raspberry Pi OS and Docker with Compose v2. From the project folder on the Pi, create `.env` if you don't already have one and open it in an editor.

```sh
test -e .env || cp .env.example .env
nano .env
```

Add `MISTRAL_API_KEY` or `GEMINI_API_KEY` for the scanning providers you use. The example `.env` publishes port `8765` on the Pi's network interfaces. If you're reusing an older `.env`, set `SHEKEL_BIND_ADDRESS=0.0.0.0` for that same setup. The app has no login, so keep the port on your trusted private network and leave router port forwarding off.

```sh
docker compose up -d --build --wait
docker compose ps
```

On your phone, tablet, or PC, open `http://raspberrypi.local:8765` on the same network. Replace `raspberrypi` with the Pi's hostname, or use its LAN IP if your device cannot resolve the name. Docker creates the `shekel-tracker_data` and `shekel-tracker_backups` volumes and keeps them when the container is rebuilt.

If you're updating an existing deployment with receipts in `/srv/shekel/data`, set `SHEKEL_DATA_VOLUME=/srv/shekel/data` and `SHEKEL_BACKUP_VOLUME=/srv/shekel/backups` in `.env` before running Compose. This keeps the existing database and backups in use.

### Open through private Tailscale HTTPS

For a Tailscale-only deployment, set `SHEKEL_BIND_ADDRESS=127.0.0.1` in `.env`, then start the app and Tailscale Serve. Substitute your configured port if you changed it.

```sh
docker compose up -d --build --wait
sudo tailscale serve --bg http://127.0.0.1:8765
tailscale serve status
```

Enable HTTPS certificates for the tailnet when prompted. Limit access to the Pi using your tailnet policy. Use Tailscale **Serve** for private access, and leave the Pi's router ports closed. On the iPhone, join the same tailnet, open that HTTPS address in Safari, and choose **Share → Add to Home Screen**. Receipt data is kept out of the offline cache and the installed app needs a connection to the Pi.

## GitHub Actions

The workflow runs tests and builds on GitHub-hosted x86-64 and ARM64 runners. After the checks pass on `main`, a hosted runner joins your tailnet and sends a Git archive of that commit to the Pi over OpenSSH. The Pi builds the release with its local Docker Engine. Its existing release script backs up SQLite, waits for the new container to become healthy, and can restore the previous image if startup fails.

1. Put the project's `.env` at `~/apps/Shekel-Tracker/.env` under the Pi SSH account that runs Docker. The script also accepts `~/Shekel-Tracker/.env`. Add the deployment key's public half to that account's `~/.ssh/authorized_keys`. For an existing `/srv/shekel` deployment, the release script continues to use `/srv/shekel/tracker.env` and its existing data folders.
2. Ensure the Pi is on Tailscale and the deployment key's Tailscale tag can reach its OpenSSH port. Use a tagged, reusable, ephemeral auth key that is pre-approved if your tailnet requires approval. The workflow connects to the Pi's existing OpenSSH server over Tailscale.
3. In GitHub, open **Settings → Secrets and variables → Actions** and create these repository secrets.

| Secret | Value |
| --- | --- |
| `PI_HOST` | The Pi's Tailscale IP address or MagicDNS hostname |
| `PI_PORT` | The Pi's SSH port, usually `22` |
| `PI_USER` | The Pi deployment account |
| `PI_SSH_KEY` | The complete private deployment key, with no interactive passphrase |
| `TS_AUTH_KEY` | The Tailscale auth key used by GitHub Actions |
| `PI_SSH_KNOWN_HOSTS` | The Pi's verified public SSH host-key entry, including the host name or IP |

4. Run the following on the Pi with the exact host and port used in your secrets, then copy the printed line into the `PI_SSH_KNOWN_HOSTS` repository secret.

   ```sh
   pi_host='100.101.102.103'
   pi_port='22'
   known_host="$pi_host"
   if [ "$pi_port" != 22 ]; then known_host="[$pi_host]:$pi_port"; fi
   printf '%s %s\n' "$known_host" "$(cut -d ' ' -f 1,2 /etc/ssh/ssh_host_ed25519_key.pub)"
   ```

5. Push to `main` and open **Actions → Test and deploy**. The deploy job uses the `raspberry-pi` environment. If that environment requires an approval, the job waits at that gate. Pull requests only run tests.

The Pi keeps the database and backups in its Docker volumes by default. The deploy job only needs the `.env` and write access to its containing directory on the Pi. It does not need a GitHub checkout or GitHub credentials there.

## Back up and restore

The release script takes a pre-deployment backup. Take periodic backups even when the code has not changed:

```sh
docker compose exec -T tracker \
  flask --app shekel backup "/backups/manual-$(date -u +%Y%m%dT%H%M%SZ).sqlite3"
```

Backups use SQLite's online backup API and pass an integrity check. Use `docker compose cp tracker:/backups/. ./backups` to copy them out of the volume. Keep copies in a private off-device destination. To restore, stop `tracker`, preserve the current database alongside any `-wal` or `-shm` file, then restore the chosen backup to `/data/shekel.sqlite3` in the storage used by the container. The restored file must be writable by UID `10001` before restarting. For legacy `/srv/shekel` deployments, run Compose with `--env-file /srv/shekel/tracker.env` and set `SHEKEL_CONFIG`, `SHEKEL_DATA_VOLUME`, and `SHEKEL_BACKUP_VOLUME` to the existing file and directories.
