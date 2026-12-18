const en = {
  overview: "Overview", receipts: "Receipts", products: "Products", navigation: "Navigation",
  workspace: "Grocery tracker", add: "Add receipt", previous: "Previous month", next: "Next month",
  month: "Month", currency: "Amounts in Israeli shekels", spending: "Monthly spending",
  tracked: "Across saved receipts", logged: "Receipts logged", thisMonth: "Selected month",
  average: "Average receipt", perTrip: "Per grocery trip", categories: "Spending by category",
  categoriesHint: "How your grocery spending breaks down", stores: "Supermarket spending",
  storesHint: "Total paid at each supermarket", recent: "Recent receipts", viewAll: "View all",
  noCategories: "No categories yet", noStores: "No supermarket spending yet", noReceipts: "No receipts this month",
  firstReceipt: "Add a receipt to see it here.", noReport: "Spending appears after you save a receipt.",
  lineItems: "Line items", addItem: "Add item", date: "Purchase date", store: "Supermarket",
  receiptTotal: "Receipt total (₪)", receiptDiscount: "Receipt-wide discount (₪)", name: "Product name",
  quantity: "Quantity", amount: "Line price (₪)", lineDiscount: "Line discount (₪)", category: "Category",
  auto: "Automatic", remove: "Remove item", save: "Save receipt", close: "Close",
  captureTitle: "Scan a receipt", captureNote: "Use a clear photo with the entire receipt in view.",
  take: "Take photo", upload: "Upload photo", manual: "Enter manually",
  privacy: "Photos are sent to Azure for scanning. Shekel Tracker does not save the image.",
  scanning: "Scanning your receipt…", review: "Review receipt", checkDetails: "Check the extracted fields against your receipt before saving.",
  matched: "Line items and discounts match the receipt total.", waiting: "Enter the receipt total to check the difference.",
  difference: "Difference from receipt total", itemSubtotal: "Calculated total",
  accept: "Save with this difference as an adjustment", noProducts: "No matching products",
  productHint: "Search previously purchased products to see their price history.",
  search: "Search products", history: "Price history", unitPrice: "Per unit", adjustment: "Adjustment", discount: "Discounts",
  produce: "Produce", dairy: "Dairy & eggs", bakery: "Bakery", protein: "Meat & fish",
  pantry: "Pantry", drinks: "Drinks", household: "Household", other: "Other",
  receipt_already_saved: "A previous attempt saved this receipt. Check your receipt history before entering it again.",
  error: "Something went wrong. Try again.", scan_unconfigured: "Receipt scanning is unavailable until Azure is configured. You can enter this receipt manually.",
  image_size: "Choose a photo under 16 MB and 26 megapixels with both sides at least 64 pixels.",
  image_format: "Choose a JPEG, PNG, WebP, or HEIC photo.",
  provider_error: "Azure could not scan this receipt. Retake the photo or enter the details manually.",
  provider_timeout: "The scan timed out. Try again or enter this receipt manually.",
  invalid_merchant: "Enter a supermarket name.", invalid_date: "Enter a valid purchase date.",
  invalid_money: "Enter non-negative prices and discounts with up to two decimal places.",
  invalid_items: "Enter between 1 and 300 line items.", invalid_name: "Enter a name for every item.",
  invalid_quantity: "Enter a positive quantity with up to three decimal places.",
  invalid_discount: "A discount cannot exceed the amount it applies to.",
  total_mismatch: "Review the difference or confirm the adjustment before saving."
};
const he = {
  overview: "סקירה", receipts: "קבלות", products: "מוצרים", navigation: "ניווט",
  workspace: "מעקב קניות", add: "הוספת קבלה", previous: "חודש קודם", next: "חודש הבא",
  month: "חודש", currency: "הסכומים בשקלים חדשים", spending: "הוצאות חודשיות",
  tracked: "לפי הקבלות שנשמרו", logged: "קבלות שנשמרו", thisMonth: "החודש שנבחר",
  average: "ממוצע לקבלה", perTrip: "לכל קנייה", categories: "הוצאות לפי קטגוריה",
  categoriesHint: "חלוקת הוצאות הקנייה", stores: "הוצאות לפי סופרמרקט",
  storesHint: "סך התשלומים בכל סופרמרקט", recent: "קבלות אחרונות", viewAll: "לכל הקבלות",
  noCategories: "אין קטגוריות עדיין", noStores: "אין עדיין הוצאות בסופרמרקטים", noReceipts: "אין קבלות בחודש זה",
  firstReceipt: "אפשר להוסיף קבלה והיא תופיע כאן.", noReport: "ההוצאות יופיעו לאחר שמירת קבלה.",
  lineItems: "פריטים", addItem: "הוספת פריט", date: "תאריך קנייה", store: "סופרמרקט",
  receiptTotal: "סך הקבלה (₪)", receiptDiscount: "הנחה לכל הקבלה (₪)", name: "שם המוצר",
  quantity: "כמות", amount: "מחיר שורה (₪)", lineDiscount: "הנחת פריט (₪)", category: "קטגוריה",
  auto: "אוטומטית", remove: "הסרת פריט", save: "שמירת קבלה", close: "סגירה",
  captureTitle: "סריקת קבלה", captureNote: "כדאי לצלם תמונה חדה שבה רואים את כל הקבלה.",
  take: "צילום תמונה", upload: "העלאת תמונה", manual: "הזנה ידנית",
  privacy: "התמונות נשלחות לסריקה ב־Azure. התמונות אינן נשמרות ב־Shekel Tracker.",
  scanning: "הקבלה נסרקת…", review: "בדיקת קבלה", checkDetails: "לפני השמירה, יש להשוות את הנתונים לקבלה.",
  matched: "סכום הפריטים לאחר ההנחות תואם לסך הקבלה.", waiting: "יש להזין את סך הקבלה כדי לבדוק את ההפרש.",
  difference: "הפרש מסך הקבלה", itemSubtotal: "סכום מחושב",
  accept: "שמירה עם ההפרש כהתאמה", noProducts: "לא נמצאו מוצרים מתאימים",
  productHint: "חיפוש במוצרים שנרכשו להצגת היסטוריית מחירים.",
  search: "חיפוש מוצרים", history: "היסטוריית מחירים", unitPrice: "ליחידה", adjustment: "התאמה", discount: "הנחות",
  produce: "פירות וירקות", dairy: "חלב וביצים", bakery: "לחמים ומאפים", protein: "בשר ודגים",
  pantry: "מזווה", drinks: "משקאות", household: "מוצרי בית", other: "אחר",
  receipt_already_saved: "הקבלה נשמרה בניסיון קודם. יש לבדוק את היסטוריית הקבלות לפני שמירה נוספת.",
  error: "אירעה שגיאה. כדאי לנסות שוב.", scan_unconfigured: "כדי לסרוק יש להגדיר חיבור ל־Azure. אפשר להזין את הקבלה ידנית.",
  image_size: "יש לבחור תמונה עד 16 מגה־בייט ו־26 מגה־פיקסל, ברוחב ובגובה של 64 פיקסלים לפחות.",
  image_format: "יש לבחור תמונת JPEG, PNG, WebP או HEIC.",
  provider_error: "הסריקה ב־Azure נכשלה. אפשר לצלם שוב או להזין את הפרטים ידנית.",
  provider_timeout: "זמן הסריקה הסתיים. אפשר לנסות שוב או להזין ידנית.",
  invalid_merchant: "יש להזין שם סופרמרקט.", invalid_date: "יש להזין תאריך קנייה תקין.",
  invalid_money: "יש להזין סכומים חיוביים או אפס ועד שתי ספרות אחרי הנקודה.",
  invalid_items: "יש להזין בין פריט אחד ל־300 פריטים.", invalid_name: "יש להזין שם לכל פריט.",
  invalid_quantity: "יש להזין כמות חיובית ועד שלוש ספרות אחרי הנקודה.",
  invalid_discount: "ההנחה לא יכולה לעלות על הסכום שעליו היא חלה.",
  total_mismatch: "יש לבדוק את ההפרש או לאשר את ההתאמה לפני השמירה."
};

const $ = (id) => document.getElementById(id);
const editor = $("editor");
const categoryKeys = ["produce", "dairy", "bakery", "protein", "pantry", "drinks", "household", "other"];
const colors = ["#52765b", "#a8b687", "#d0a166", "#7e96a1", "#b58783", "#6a846f", "#b7a68e", "#818277"];
const postHeaders = {"X-Shekel-Request": "1"};
const escapeHTML = (text) => String(text ?? "").replace(/[&<>"']/g, (c) => ({
  "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
})[c]);
const icon = (name) => `<i class="icon ${name}" aria-hidden="true"></i>`;
const t = (key) => (language === "he" ? he : en)[key] || en[key] || en.error;
const localDate = () => {
  const now = new Date();
  return [now.getFullYear(), now.getMonth() + 1, now.getDate()].map((part) => String(part).padStart(2, "0")).join("-");
};
let language = "en";
try { language = localStorage.getItem("shekel-language") === "he" ? "he" : "en"; } catch {}
let month = localDate().slice(0, 7);
let viewCounter = 0;
let scanRequest;
let photoURL;
let searchRequest;
let saving = false;
let requestId;
let moneyFormat;
let dayFormat;
let monthFormat;

function applyLanguage() {
  const locale = language === "he" ? "he-IL" : "en-IL";
  document.documentElement.lang = language;
  document.documentElement.dir = language === "he" ? "rtl" : "ltr";
  $("language").querySelector("span").textContent = language === "he" ? "English" : "עברית";
  moneyFormat = new Intl.NumberFormat(locale, {style: "currency", currency: "ILS"});
  dayFormat = new Intl.DateTimeFormat(locale, {dateStyle: "medium", timeZone: "UTC"});
  monthFormat = new Intl.DateTimeFormat(locale, {year: "numeric", month: "long", timeZone: "UTC"});
  document.querySelectorAll("[data-t]").forEach((node) => { node.textContent = t(node.dataset.t); });
  document.querySelectorAll("[data-aria]").forEach((node) => node.setAttribute("aria-label", t(node.dataset.aria)));
}

const money = (cents) => `<bdi>${moneyFormat.format(cents / 100)}</bdi>`;
const showDate = (iso) => dayFormat.format(new Date(`${iso}T00:00:00Z`));
const safeCategory = (category) => [...categoryKeys, "discount", "adjustment"].includes(category) ? category : "other";
const bdi = (text) => `<bdi>${escapeHTML(text)}</bdi>`;

async function api(path, init) {
  const response = await fetch(path, init);
  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(body.error || "error");
  }
  return response.json();
}

function message(element, key) {
  element.textContent = key ? t(key) : "";
  element.hidden = !key;
}

function empty(title, note, glyph, withButton = false) {
  return `<div class="empty"><span class="empty-icon">${icon(glyph)}</span><strong>${t(title)}</strong>${note ? `<p>${t(note)}</p>` : ""}
    ${withButton ? `<button class="button secondary" data-add>${icon("plus")}${t("add")}</button>` : ""}</div>`;
}

function receiptRows(receipts, withButton) {
  if (!receipts.length) return empty("noReceipts", "firstReceipt", "receipt", withButton);
  return `<div class="receipt-list">${receipts.map((r) => `<button class="receipt-row" data-receipt="${r.id}">
    <span class="metric-icon">${icon("receipt")}</span><span><b>${bdi(r.merchant)}</b><small>${showDate(r.purchased_on)}</small></span>
    <strong>${money(r.total)}</strong>${icon("right")}</button>`).join("")}</div>`;
}

function metric(label, value, help, glyph, highlight = false) {
  return `<article class="card metric ${highlight ? "feature" : ""}">
    <h2 class="metric-label"><span class="metric-icon">${icon(glyph)}</span>${t(label)}</h2>
    <div><strong>${value}</strong><small>${t(help)}</small></div>
  </article>`;
}

function categoryChart(rows) {
  const positive = rows.filter((row) => row.total > 0);
  const sum = positive.reduce((total, row) => total + row.total, 0);
  let cursor = 0;
  let segments = positive.map((row, index) => {
    const end = cursor + (row.total / sum) * 100;
    const segment = `${colors[index % colors.length]} ${cursor}% ${end}%`;
    cursor = end;
    return segment;
  }).join(",");
  return `<div class="chart-body">
    <div class="donut" ${segments ? `style="--segments:${segments}"` : ""} aria-hidden="true"><span><b>${money(sum)}</b></span></div>
    ${rows.length ? `<div class="chart-legend">${rows.map((row) => {
      const index = positive.indexOf(row);
      return `<div class="legend-line"><span class="dot" style="--dot:${index >= 0 ? colors[index % colors.length] : "#b4b9ae"}"></span>
        <span>${t(safeCategory(row.category))}</span><strong>${money(row.total)}</strong></div>`;
    }).join("")}</div>` : `<div class="empty"><strong>${t("noCategories")}</strong><p>${t("noReport")}</p></div>`}
  </div>`;
}

function storeBars(stores) {
  if (!stores.length) return empty("noStores", "noReport", "basket");
  const highest = Math.max(stores[0].total, 1);
  return `<div class="store-list">${stores.map((row) => `<div class="store-row">
    <div class="money-row"><span>${bdi(row.merchant)}</span><strong>${money(row.total)}</strong></div>
    <div class="bar" aria-hidden="true"><span style="width:${100 * row.total / highest}%"></span></div>
  </div>`).join("")}</div>`;
}

function dashboard(data) {
  const count = data.receipts.length;
  return `<div class="dashboard">
    <div class="metrics">
      ${metric("spending", money(data.total), "tracked", "chart", true)}
      ${metric("logged", count, "thisMonth", "receipt")}
      ${metric("average", money(count ? Math.round(data.total / count) : 0), "perTrip", "basket")}
    </div>
    <div class="reports">
      <section class="card report"><div class="card-heading"><div><h2>${t("categories")}</h2><p>${t("categoriesHint")}</p></div></div>${categoryChart(data.categories)}</section>
      <section class="card report"><div class="card-heading"><div><h2>${t("stores")}</h2><p>${t("storesHint")}</p></div></div>${storeBars(data.stores)}</section>
    </div>
    <section class="card recent"><div class="card-heading"><h2>${t("recent")}</h2><a class="link-button" href="#receipts">${t("viewAll")}</a></div>
      ${receiptRows(data.receipts.slice(0, 5), true)}</section>
  </div>`;
}

async function loadProducts() {
  const field = $("product-search");
  if (!field) return;
  searchRequest?.abort();
  const controller = new AbortController();
  searchRequest = controller;
  try {
    const list = await api(`/api/products?q=${encodeURIComponent(field.value)}`, {signal: controller.signal});
    if (field !== $("product-search")) return;
    message($("page-error"));
    $("product-list").innerHTML = list.length ? list.map((product) =>
      `<button class="receipt-row" data-product="${product.id}" data-name="${escapeHTML(product.name)}">
        <span class="metric-icon">${icon("box")}</span><span><b>${bdi(product.name)}</b><small>${t(safeCategory(product.category))}</small></span>
        <strong>${product.purchases}</strong>${icon("right")}
      </button>`).join("") : empty("noProducts", null, "box");
  } catch (error) {
    if (error.name !== "AbortError" && field === $("product-search")) message($("page-error"), error.message);
  }
}

async function render() {
  const ticket = ++viewCounter;
  const page = ["receipts", "products"].includes(location.hash.slice(1)) ? location.hash.slice(1) : "overview";
  $("page-title").textContent = t(page);
  $("month-toolbar").hidden = page === "products";
  $("month-label").textContent = monthFormat.format(new Date(`${month}-01T00:00:00Z`));
  $("month").value = month;
  document.querySelectorAll("[data-nav]").forEach((node) => {
    if (node.dataset.nav === page) node.setAttribute("aria-current", "page");
    else node.removeAttribute("aria-current");
  });
  message($("page-error"));
  $("view").replaceChildren();
  if (page === "products") {
    $("view").innerHTML = `<section class="card product-card"><h2>${t("history")}</h2><p class="hint">${t("productHint")}</p>
      <label class="product-search" style="display:block"><input type="search" id="product-search" aria-label="${t("search")}" placeholder="${t("search")}" dir="auto"></label>
      <div id="product-list" class="receipt-list"></div></section>`;
    $("product-search").addEventListener("input", loadProducts);
    await loadProducts();
    return;
  }
  try {
    const data = await api(`/api/journal?month=${encodeURIComponent(month)}`);
    if (ticket !== viewCounter) return;
    $("view").innerHTML = page === "overview" ? dashboard(data) : `<section class="card recent"><h2>${t("receipts")}</h2>${receiptRows(data.receipts, true)}</section>`;
  } catch (error) {
    if (ticket === viewCounter) message($("page-error"), error.message);
  }
}

function shiftMonth(delta) {
  const [year, selection] = month.split("-").map(Number);
  const shifted = new Date(Date.UTC(year, selection - 1 + delta, 1));
  if (shifted.getUTCFullYear() >= 100 && shifted.getUTCFullYear() < 10000) {
    month = shifted.toISOString().slice(0, 7);
    render();
  }
}

function resetEditor() {
  $("details").ticket = undefined;
  requestId = undefined;
  scanRequest?.abort();
  scanRequest = undefined;
  if (photoURL) URL.revokeObjectURL(photoURL);
  photoURL = undefined;
  $("photo-preview").removeAttribute("src");
  $("photo-preview").hidden = true;
  $("capture-options").hidden = true;
  $("review").hidden = true;
  $("details").hidden = true;
  $("details").replaceChildren();
  $("camera").value = "";
  $("upload").value = "";
  $("review").reset();
  $("items").replaceChildren();
  message($("scan-status"));
  message($("editor-error"));
}

function openEditor(title) {
  resetEditor();
  $("editor-title").textContent = title;
  if (!editor.open) editor.showModal();
}

function openCapture() {
  openEditor(t("add"));
  $("capture-options").hidden = false;
}

function addItem(item = {}) {
  const row = document.createElement("div");
  row.className = "item";
  const option = (key) => `<option value="${key}" ${key === item.category ? "selected" : ""}>${t(key)}</option>`;
  row.innerHTML = `<label class="item-name"><span>${t("name")}</span><input data-field="name" maxlength="160" required dir="auto" value="${escapeHTML(item.name)}"></label>
    <button type="button" class="icon-button" data-remove aria-label="${t("remove")}">${icon("close")}</button>
    <label><span>${t("quantity")}</span><input data-field="quantity" type="number" inputmode="decimal" step=".001" min=".001" required value="${escapeHTML(item.quantity ?? 1)}"></label>
    <label><span>${t("amount")}</span><input data-field="amount" type="number" inputmode="decimal" step=".01" min="0" required value="${escapeHTML(item.amount)}"></label>
    <label class="discount-input"><span>${t("lineDiscount")}</span><input data-field="discount" type="number" inputmode="decimal" step=".01" min="0" value="${escapeHTML(item.discount ?? 0)}"></label>
    <label class="category-input"><span>${t("category")}</span><select data-field="category"><option value="">${t("auto")}</option>${categoryKeys.map(option).join("")}</select></label>`;
  $("items").append(row);
  return row;
}

function openReview(draft = {}) {
  requestId = Array.from(crypto.getRandomValues(new Uint8Array(16)), (byte) => byte.toString(16).padStart(2, "0")).join("");
  $("capture-options").hidden = true;
  $("review").hidden = false;
  $("editor-title").textContent = t("review");
  $("merchant").value = draft.merchant ?? "";
  $("date").value = draft.date ?? localDate();
  $("total").value = draft.total ?? "";
  $("discount").value = draft.discount ?? 0;
  (draft.items?.length ? draft.items : [{}]).slice(0, 300).forEach(addItem);
  validateTotal();
}

function collect() {
  return {
    merchant: $("merchant").value, date: $("date").value, total: $("total").value, discount: $("discount").value || "0",
    requestId, acceptAdjustment: $("accept").checked,
    items: [...$("items").children].map((row) => Object.fromEntries(
      [...row.querySelectorAll("[data-field]")].map((input) => [input.dataset.field, input.value || (input.dataset.field === "discount" ? "0" : "")])
    ))
  };
}

function validateTotal() {
  const draft = collect();
  const summary = $("validation");
  const cents = (value) => Math.round(Number(value) * 100);
  const expected = draft.items.reduce((sum, item) => sum + cents(item.amount) - cents(item.discount), 0) - cents(draft.discount);
  const diff = cents(draft.total) - expected;
  const complete = draft.total !== "" && draft.items.length > 0 && draft.items.every((item) => item.amount !== "");
  summary.classList.toggle("warn", complete && diff !== 0);
  summary.innerHTML = !complete ? t("waiting") : diff === 0 ? t("matched") :
    `${t("itemSubtotal")} · ${money(expected)}<br>${t("difference")} · <strong>${money(diff)}</strong>`;
  $("accept-row").hidden = !complete || diff === 0;
  if ($("accept-row").hidden) $("accept").checked = false;
  $("save").disabled = saving || !complete || (diff !== 0 && !$("accept").checked);
}

async function scanFile(input) {
  const photo = input.files[0];
  if (!photo) return;
  resetEditor();
  if (photo.size > 15.9 * 1024 * 1024) {
    $("capture-options").hidden = false;
    message($("editor-error"), "image_size");
    return;
  }
  photoURL = URL.createObjectURL(photo);
  $("photo-preview").src = photoURL;
  message($("scan-status"), "scanning");
  const controller = new AbortController();
  scanRequest = controller;
  const body = new FormData();
  body.append("receipt", photo);
  try {
    const draft = await api("/api/scan", {method: "POST", headers: postHeaders, body, signal: controller.signal});
    if (scanRequest !== controller || !editor.open) return;
    message($("scan-status"));
    openReview(draft);
    message($("scan-status"), "checkDetails");
  } catch (error) {
    if (controller.signal.aborted || !editor.open) return;
    message($("scan-status"));
    $("capture-options").hidden = false;
    message($("editor-error"), error.message);
  }
}

async function submit(event) {
  event.preventDefault();
  if (saving || $("save").disabled) return;
  saving = true;
  $("close").disabled = true;
  validateTotal();
  message($("editor-error"));
  const draft = collect();
  try {
    await api("/api/receipts", {method: "POST", headers: {...postHeaders, "Content-Type": "application/json"}, body: JSON.stringify(draft)});
    editor.close();
    month = draft.date.slice(0, 7);
    if (location.hash === "#products") location.hash = "#receipts";
    else render();
  } catch (error) {
    message($("editor-error"), error.message);
    $("editor-error").scrollIntoView({block: "nearest"});
  } finally {
    saving = false;
    $("close").disabled = false;
    validateTotal();
  }
}

async function showDetails(button) {
  const isReceipt = Boolean(button.dataset.receipt);
  openEditor(isReceipt ? t("receipts") : t("history"));
  const target = $("details");
  const ticket = Symbol();
  target.ticket = ticket;
  try {
    const result = isReceipt ? await api(`/api/receipts/${button.dataset.receipt}`) :
      await api(`/api/products/${button.dataset.product}/prices`);
    if (!editor.open || target.ticket !== ticket) return;
    if (isReceipt) {
      $("editor-title").textContent = result.merchant;
      target.innerHTML = `<div class="money-row"><span>${showDate(result.purchased_on)}</span><strong>${money(result.total)}</strong></div>
        <div class="details-list">${result.items.map((item) => `<div class="money-row">
          <span>${bdi(item.name)} <small>× ${bdi(item.quantity)}</small></span><strong>${money(item.amount - item.discount)}</strong>
        </div>`).join("")}
        ${result.discount ? `<div class="money-row"><span>${t("discount")}</span><strong>${money(-result.discount)}</strong></div>` : ""}
        ${result.adjustment ? `<div class="money-row"><span>${t("adjustment")}</span><strong>${money(result.adjustment)}</strong></div>` : ""}</div>`;
    } else {
      $("editor-title").textContent = button.dataset.name;
      target.innerHTML = `<h3>${t("history")}</h3><div class="details-list">${result.map((item) => `<div class="money-row">
        <span>${bdi(item.merchant)}<br><small>${showDate(item.purchased_on)}</small></span>
        <strong>${money(Math.round((item.amount - item.discount) / Number(item.quantity)))} <small>${t("unitPrice")}</small></strong>
      </div>`).join("")}</div>`;
    }
    target.hidden = false;
  } catch (error) {
    if (editor.open && target.ticket === ticket) message($("editor-error"), error.message);
  }
}

$("language").addEventListener("click", () => {
  language = language === "en" ? "he" : "en";
  try { localStorage.setItem("shekel-language", language); } catch {}
  applyLanguage();
  render();
});
$("previous").addEventListener("click", () => shiftMonth(-1));
$("next").addEventListener("click", () => shiftMonth(1));
$("month").addEventListener("change", (event) => {
  if (/^\d{4}-\d{2}$/.test(event.target.value)) { month = event.target.value; render(); }
});
$("view").addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (button?.hasAttribute("data-add")) openCapture();
  if (button?.matches("[data-receipt], [data-product]")) showDetails(button);
});
$("add").addEventListener("click", openCapture);
$("close").addEventListener("click", () => editor.close());
editor.addEventListener("cancel", (event) => { if (saving) event.preventDefault(); });
editor.addEventListener("close", resetEditor);
$("manual").addEventListener("click", () => { message($("editor-error")); openReview(); });
$("camera").addEventListener("change", (event) => scanFile(event.target));
$("upload").addEventListener("change", (event) => scanFile(event.target));
$("photo-preview").addEventListener("load", () => { $("photo-preview").hidden = false; });
$("add-item").addEventListener("click", () => {
  if ($("items").children.length >= 300) return;
  addItem().querySelector("input").focus();
  validateTotal();
});
$("items").addEventListener("click", (event) => {
  const remove = event.target.closest("[data-remove]");
  if (!remove) return;
  remove.closest(".item").remove();
  validateTotal();
});
$("review").addEventListener("input", (event) => {
  if (event.target.id !== "accept") $("accept").checked = false;
  validateTotal();
});
$("review").addEventListener("submit", submit);
window.addEventListener("hashchange", render);
applyLanguage();
render();
if ("serviceWorker" in navigator) navigator.serviceWorker.register("/sw.js").catch(() => {});
