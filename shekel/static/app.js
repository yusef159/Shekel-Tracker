const en = {
  overview: "Overview", receipts: "Receipts", products: "Products", navigation: "Navigation",
  settings: "Settings", displaySettings: "Display", languageLabel: "Language", appearance: "Appearance",
  settingsLoadError: "Shared settings could not be loaded.", settingsSaveError: "The setting could not be saved.",
  lightMode: "Light mode", darkMode: "Dark mode",
  scanModel: "Receipt scanning model", modelLoading: "Loading scanning models…",
  modelListError: "Scanning models could not be loaded. Refresh to try again.",
  googleKeyNeeded: "Set GEMINI_API_KEY on the server to use Google models.",
  mistralKeyNeeded: "Set MISTRAL_API_KEY on the server to use Mistral.",
  "gemini-4-neon": "An option for dense Hebrew receipts and tricky line items. Requires Google’s paid API tier.",
  "gemini-4-hydrogen": "Google’s faster option for everyday receipt photos. Available on Google’s free and paid API tiers.",
  "mistral-ocr-4-1": "Dedicated document OCR with structured extraction and a text fallback.",
  workspace: "Grocery tracker", add: "Add receipt", previous: "Previous month", next: "Next month",
  month: "Month", currency: "Amounts in Israeli shekels", spending: "Monthly spending",
  chooseMonth: "Choose month", months: "Months", year: "Year", currentMonth: "This month",
  previousYear: "Previous year", nextYear: "Next year",
  receiptDetails: "Store and receipt details", receiptSummary: "Totals and payment", taxDetails: "Subtotal and tax",
  savedReceiptDetails: "Store, receipt and payment details",
  storeAddress: "Store address", storePhone: "Store phone", receiptNumber: "Receipt number",
  taxInvoiceNumber: "Tax invoice number", purchaseTime: "Purchase time", cashier: "Cashier",
  printedSubtotal: "Printed subtotal (₪)", taxTotal: "VAT amount (₪)", discountTotal: "Printed total savings (₪)",
  amountPaid: "Amount paid or tendered (₪)", cashChange: "Change returned (₪)",
  payments: "Payments", addPayment: "Add payment", removePayment: "Remove payment",
  paymentMethod: "Payment method", paymentAmount: "Tendered amount (₪)", unspecifiedPayment: "Unspecified",
  cash: "Cash", credit_card: "Credit card", debit_card: "Debit card", card: "Card",
  mobile_payment: "Mobile payment", gift_card: "Gift card", voucher: "Voucher", check: "Check",
  bank_transfer: "Bank transfer", otherPayment: "Other payment method",
  tracked: "Across saved receipts", logged: "Receipts logged", thisMonth: "Selected month",
  average: "Average receipt", perTrip: "Per grocery trip", categories: "Spending by category",
  categoriesHint: "How your grocery spending breaks down", stores: "Supermarket spending",
  storesHint: "Total paid at each supermarket", recent: "Recent receipts", viewAll: "View all",
  noCategories: "No categories yet", noStores: "No supermarket spending yet", noReceipts: "No receipts this month",
  firstReceipt: "Add a receipt to see it here.", noReport: "Spending appears after you save a receipt.",
  lineItems: "Line items", addItem: "Add item", date: "Purchase date", store: "Supermarket",
  oneItemLine: "1 line item", itemLines: "{count} line items",
  receiptTotal: "Receipt total (₪)", receiptDiscount: "Receipt-wide discount (₪)", name: "Product name",
  barcode: "Barcode", invalid_barcode: "The item barcode contains an unsupported character or is too long.",
  quantity: "Quantity", finalPrice: "Total", lineDiscount: "Discount", category: "Category",
  quantityUnit: "Sold by", pieces: "Pieces", pieceShort: "pcs", kilograms: "Kilograms",
  weight: "Weight (kg)", printedRate: "Base price", pricePerPiece: "Unit",
  pricePerKg: "Per kg", perPiece: "per piece", perKg: "per kg",
  kgShort: "kg", lineTotal: "Line total", afterLineDiscount: "After line discount",
  auto: "Automatic", remove: "Remove item", save: "Save receipt", close: "Close",
  captureTitle: "Scan a receipt", captureNote: "Use a clear photo with the entire receipt in view.",
  take: "Take photo", upload: "Upload photo", manual: "Enter manually",
  privacy: "The selected provider processes the photo. Shekel Tracker does not save it on the server.",
  scanPrivacy: "The photo is sent to {provider} for scanning. Shekel Tracker does not save it on the server.",
  scanning: "Scanning your receipt…", review: "Review receipt",
  viewPhoto: "View full photo", receiptPhoto: "Receipt photo", actualSize: "Actual size", fitPhoto: "Fit to screen",
  scanHint: "Reading the items, prices, and totals. This can take a moment.",
  savingReceipt: "Saving receipt…", savedReceipt: "Receipt saved",
  partialScan: "Only part of the receipt could be read. Check the extracted details and fill in anything missing before saving.",
  unverifiedItems: "Some item lines could not be confirmed. Compare the list with the receipt and add any missing items before saving.",
  verificationUnavailable: "The second scan could not finish. Check each item name and line against the receipt before saving.",
  matched: "Line items and discounts match the receipt total.", waiting: "Enter the receipt total to check the difference.",
  difference: "Difference from receipt total", itemSubtotal: "Calculated total",
  noProducts: "No matching products",
  productHint: "Search previously purchased products to see their price history.",
  search: "Search products", history: "Price history", unitPrice: "Per unit", adjustment: "Adjustment", discount: "Discounts",
  produce: "Produce", dairy: "Dairy & eggs", bakery: "Bakery", protein: "Meat & fish",
  pantry: "Pantry", drinks: "Drinks", household: "Household", other: "Other",
  frozen: "Frozen foods", snacks: "Snacks & sweets", personal_care: "Personal care & hygiene",
  cleaning: "Cleaning & laundry", disposables: "Disposables & packaging",
  deli: "Deli & prepared salads", baby_pets: "Baby & pet supplies",
  receipt_already_saved: "A previous attempt saved this receipt. Check your receipt history before entering it again.",
  error: "Something went wrong. Try again.", scan_unconfigured: "Set the Mistral API key to enable scanning. You can enter this receipt manually.",
  image_size: "Choose a photo under 16 MB and 26 megapixels with both sides at least 64 pixels.",
  image_format: "Choose a JPEG, PNG, WebP, or HEIC photo.",
  gemini_unconfigured: "Set the Gemini API key in the server environment or choose another model in Settings.",
  invalid_scan_model: "This scanning model is unavailable. Choose a model in Settings.",
  provider_error: "The scanning service could not process this receipt. Try again or enter it manually.",
  provider_timeout: "The scan timed out. Try again or enter this receipt manually.",
  provider_access: "The scanning service denied access. Check the API key and whether your account can use the selected model.",
  provider_credits: "Billing is blocking scans. Check the provider’s API credits and billing, or enter the receipt manually.",
  provider_rate_limit: "The scanning service is busy or has reached a rate limit. Wait a moment and try again, or enter the receipt manually.",
  receipt_unreadable: "No receipt details could be read. Retake the photo with the receipt filling the frame and the print in focus, or enter it manually.",
  invalid_merchant: "Enter a supermarket name.", invalid_date: "Enter a valid purchase date.",
  invalid_purchase_time: "Enter the time in 24-hour format (HH:MM).",
  invalid_receipt_details: "Check the length and format of the receipt details.",
  invalid_payment: "Check the payment entries.",
  invalid_money: "Enter non-negative amounts with up to two decimal places.",
  invalid_items: "Enter between 1 and 300 line items.", invalid_name: "Enter a name for every item.",
  invalid_quantity: "Enter a positive quantity with up to three decimal places.",
  invalid_quantity_unit: "Choose pieces, kilograms, or unspecified for the item.",
  invalid_discount: "A discount cannot exceed the amount it applies to."
};
const he = {
  overview: "סקירה", receipts: "קבלות", products: "מוצרים", navigation: "ניווט",
  settings: "הגדרות", displaySettings: "תצוגה", languageLabel: "שפה", appearance: "ערכת צבעים",
  settingsLoadError: "לא ניתן היה לטעון את ההגדרות המשותפות.", settingsSaveError: "לא ניתן היה לשמור את ההגדרה.",
  lightMode: "מצב בהיר", darkMode: "מצב כהה",
  scanModel: "מודל לסריקת קבלות", modelLoading: "מודלי הסריקה נטענים…",
  modelListError: "לא ניתן לטעון את מודלי הסריקה. כדאי לרענן את הדף ולנסות שוב.",
  googleKeyNeeded: "כדי להשתמש במודלים של Google, יש להגדיר GEMINI_API_KEY בשרת.",
  mistralKeyNeeded: "כדי להשתמש ב־Mistral, יש להגדיר MISTRAL_API_KEY בשרת.",
  "gemini-4-neon": "אפשרות לקבלות צפופות בעברית ולפריטים שקשה לפענח. נדרשת תוכנית API בתשלום של Google.",
  "gemini-4-hydrogen": "האפשרות המהירה של Google לסריקת קבלות רגילות. זמינה בתוכניות API חינמיות ובתשלום.",
  "mistral-ocr-4-1": "מודל ייעודי לקריאת מסמכים עם חילוץ שדות וגיבוי המבוסס על הטקסט שזוהה.",
  workspace: "מעקב קניות", add: "הוספת קבלה", previous: "חודש קודם", next: "חודש הבא",
  month: "חודש", currency: "הסכומים בשקלים חדשים", spending: "הוצאות חודשיות",
  chooseMonth: "בחירת חודש", months: "חודשים", year: "שנה", currentMonth: "החודש הנוכחי",
  previousYear: "שנה קודמת", nextYear: "שנה הבאה",
  receiptDetails: "פרטי החנות והקבלה", receiptSummary: "סכומים ותשלום", taxDetails: "סכום ביניים ומע״מ",
  savedReceiptDetails: "פרטי החנות, הקבלה והתשלום",
  storeAddress: "כתובת החנות", storePhone: "טלפון החנות", receiptNumber: "מספר קבלה",
  taxInvoiceNumber: "מספר חשבונית מס", purchaseTime: "שעת קנייה", cashier: "שם הקופאי/ת",
  printedSubtotal: "סכום ביניים מודפס (₪)", taxTotal: "סכום מע״מ (₪)", discountTotal: "סך ההנחות המודפס (₪)",
  amountPaid: "סכום ששולם לפני עודף (₪)", cashChange: "עודף שהוחזר (₪)",
  payments: "תשלומים", addPayment: "הוספת תשלום", removePayment: "הסרת תשלום",
  paymentMethod: "אמצעי תשלום", paymentAmount: "סכום ששולם (₪)", unspecifiedPayment: "לא צוין",
  cash: "מזומן", credit_card: "כרטיס אשראי", debit_card: "כרטיס חיוב מיידי", card: "כרטיס",
  mobile_payment: "תשלום בנייד", gift_card: "כרטיס מתנה", voucher: "שובר", check: "צ׳ק",
  bank_transfer: "העברה בנקאית", otherPayment: "אמצעי תשלום אחר",
  tracked: "לפי הקבלות שנשמרו", logged: "קבלות שנשמרו", thisMonth: "החודש שנבחר",
  average: "ממוצע לקבלה", perTrip: "לכל קנייה", categories: "הוצאות לפי קטגוריה",
  categoriesHint: "חלוקת הוצאות הקנייה", stores: "הוצאות לפי סופרמרקט",
  storesHint: "סך התשלומים בכל סופרמרקט", recent: "קבלות אחרונות", viewAll: "לכל הקבלות",
  noCategories: "אין קטגוריות עדיין", noStores: "אין עדיין הוצאות בסופרמרקטים", noReceipts: "אין קבלות בחודש זה",
  firstReceipt: "אפשר להוסיף קבלה והיא תופיע כאן.", noReport: "ההוצאות יופיעו לאחר שמירת קבלה.",
  lineItems: "פריטים", addItem: "הוספת פריט", date: "תאריך קנייה", store: "סופרמרקט",
  oneItemLine: "שורת פריט אחת", itemLines: "{count}  פריטים",
  receiptTotal: "סך הקבלה (₪)", receiptDiscount: "הנחה לכל הקבלה (₪)", name: "שם המוצר",
  barcode: "ברקוד", invalid_barcode: "ברקוד הפריט מכיל תו לא נתמך או ארוך מדי.",
  quantity: "כמות", finalPrice: "סך הכל (₪)", lineDiscount: "הנחה", category: "קטגוריה",
  quantityUnit: "אופן מכירה", pieces: "יחידות", pieceShort: "יח'", kilograms: "קילוגרמים",
  weight: "משקל (ק״ג)", printedRate: "מחיר בסיס", pricePerPiece: "יחידה",
  pricePerKg: "ק״ג", perPiece: "ליחידה", perKg: "לק״ג",
  kgShort: "ק״ג", lineTotal: "סה״כ שורה", afterLineDiscount: "אחרי הנחת פריט",
  auto: "אוטומטית", remove: "הסרת פריט", save: "שמירת קבלה", close: "סגירה",
  captureTitle: "סריקת קבלה", captureNote: "כדאי לצלם תמונה חדה שבה רואים את כל הקבלה.",
  take: "צילום תמונה", upload: "העלאת תמונה", manual: "הזנה ידנית",
  privacy: "התמונה מעובדת אצל הספק שנבחר. Shekel Tracker אינה שומרת אותה בשרת.",
  scanPrivacy: "התמונה נשלחת לסריקה אל {provider}. Shekel Tracker אינה שומרת אותה בשרת.",
  scanning: "הקבלה נסרקת…", review: "בדיקת קבלה",
  viewPhoto: "צפייה בתמונה המלאה", receiptPhoto: "תמונת הקבלה", actualSize: "גודל מקורי", fitPhoto: "התאמה למסך",
  scanHint: "השירות קורא את הפריטים, המחירים והסכומים. זה עשוי לקחת רגע.",
  savingReceipt: "הקבלה נשמרת…", savedReceipt: "הקבלה נשמרה",
  partialScan: "רק חלק מהקבלה נקרא. יש לבדוק את הפרטים שנקלטו ולהשלים את החסר לפני השמירה.",
  unverifiedItems: "לא ניתן היה לאמת חלק משורות הפריטים. יש להשוות לקבלה ולהשלים את הפריטים החסרים לפני השמירה.",
  verificationUnavailable: "הסריקה הנוספת לא הושלמה. יש להשוות את שמות הפריטים ואת השורות לקבלה לפני השמירה.",
  matched: "סכום הפריטים לאחר ההנחות תואם לסך הקבלה.", waiting: "יש להזין את סך הקבלה כדי לבדוק את ההפרש.",
  difference: "הפרש מסך הקבלה", itemSubtotal: "סכום מחושב",
  noProducts: "לא נמצאו מוצרים מתאימים",
  productHint: "חיפוש במוצרים שנרכשו להצגת היסטוריית מחירים.",
  search: "חיפוש מוצרים", history: "היסטוריית מחירים", unitPrice: "ליחידה", adjustment: "התאמה", discount: "הנחות",
  produce: "פירות וירקות", dairy: "חלב וביצים", bakery: "לחמים ומאפים", protein: "בשר ודגים",
  pantry: "מזווה", drinks: "משקאות", household: "מוצרי בית", other: "אחר",
  frozen: "קפואים", snacks: "חטיפים ומתוקים", personal_care: "פארם והיגיינה",
  cleaning: "ניקיון וכביסה", disposables: "חד פעמי ואריזה",
  deli: "מעדנייה וסלטים", baby_pets: "תינוקות / חיות מחמד",
  receipt_already_saved: "הקבלה נשמרה בניסיון קודם. יש לבדוק את היסטוריית הקבלות לפני שמירה נוספת.",
  error: "אירעה שגיאה. כדאי לנסות שוב.", scan_unconfigured: "כדי לסרוק יש להגדיר מפתח API של Mistral. אפשר להזין את הקבלה ידנית.",
  image_size: "יש לבחור תמונה עד 16 מגה־בייט ו־26 מגה־פיקסל, ברוחב ובגובה של 64 פיקסלים לפחות.",
  image_format: "יש לבחור תמונת JPEG, PNG, WebP או HEIC.",
  gemini_unconfigured: "יש להגדיר מפתח API של Gemini בשרת או לבחור מודל אחר בהגדרות.",
  invalid_scan_model: "מודל הסריקה הזה אינו זמין. יש לבחור מודל בהגדרות.",
  provider_error: "שירות הסריקה לא הצליח לעבד את הקבלה. אפשר לנסות שוב או להזין את הפרטים ידנית.",
  provider_timeout: "זמן הסריקה הסתיים. אפשר לנסות שוב או להזין ידנית.",
  provider_access: "הגישה לשירות הסריקה נדחתה. יש לבדוק את מפתח ה־API ואת הגישה למודל שנבחר.",
  provider_credits: "הסריקה חסומה עקב בעיית חיוב. יש לבדוק את יתרת הקרדיטים ואת הגדרות החיוב אצל הספק, או להזין את הקבלה ידנית.",
  provider_rate_limit: "יש עומס או יותר מדי בקשות לשירות הסריקה. אפשר להמתין ולנסות שוב או להזין את הקבלה ידנית.",
  receipt_unreadable: "לא נקראו פרטים מהקבלה. כדאי לצלם שוב כך שהקבלה תמלא את התמונה והכיתוב יהיה חד, או להזין אותה ידנית.",
  invalid_merchant: "יש להזין שם סופרמרקט.", invalid_date: "יש להזין תאריך קנייה תקין.",
  invalid_purchase_time: "יש להזין שעה בפורמט 24 שעות (HH:MM).",
  invalid_receipt_details: "יש לבדוק את האורך והתבנית של פרטי הקבלה.",
  invalid_payment: "יש לבדוק את פרטי התשלומים.",
  invalid_money: "יש להזין סכומים חיוביים או אפס ועד שתי ספרות אחרי הנקודה.",
  invalid_items: "יש להזין בין פריט אחד ל־300 פריטים.", invalid_name: "יש להזין שם לכל פריט.",
  invalid_quantity: "יש להזין כמות חיובית ועד שלוש ספרות אחרי הנקודה.",
  invalid_quantity_unit: "יש לבחור יחידות, קילוגרמים או לא צוין.",
  invalid_discount: "ההנחה לא יכולה לעלות על הסכום שעליו היא חלה."
};

const $ = (id) => document.getElementById(id);
const editor = $("editor");
const photoViewer = $("photo-viewer");
const monthPicker = $("month-picker");
const categoryKeys = [
  "produce", "dairy", "bakery", "protein", "pantry", "drinks", "frozen", "snacks",
  "personal_care", "cleaning", "disposables", "deli", "baby_pets", "household", "other"
];
const colors = [
  "#52765b", "#a8b687", "#d0a166", "#7e96a1", "#b58783", "#6a846f", "#b7a68e", "#818277",
  "#846dab", "#d98758", "#5a9c9b", "#c58caf", "#c2ad53", "#686f9e", "#a7624c", "#88934f"
];
const paymentMethods = ["cash", "credit_card", "debit_card", "card", "mobile_payment",
  "gift_card", "voucher", "check", "bank_transfer", "other"];
const metadataLabels = {
  store_address: "storeAddress", store_phone: "storePhone", receipt_number: "receiptNumber",
  tax_invoice_number: "taxInvoiceNumber", purchase_time: "purchaseTime", cashier: "cashier",
  subtotal: "printedSubtotal", tax_total: "taxTotal", discount_total: "discountTotal",
  amount_paid: "amountPaid", change: "cashChange"
};
const maxPayments = 20;
const postHeaders = {"X-Shekel-Request": "1"};
const escapeHTML = (text) => String(text ?? "").replace(/[&<>"']/g, (c) => ({
  "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
})[c]);
const icon = (name) => `<i class="icon ${name}" aria-hidden="true"></i>`;
const t = (key) => (language === "he" ? he : en)[key] || en[key] || en.error;
const paymentName = (method) => t(method === "other" ? "otherPayment" : method || "unspecifiedPayment");
const localDate = () => {
  const now = new Date();
  return [now.getFullYear(), now.getMonth() + 1, now.getDate()].map((part) => String(part).padStart(2, "0")).join("-");
};
let language = "en";
let themePreference = "light";
let scanModel;
let scanModels = [];
let scanModelsStatus = "modelLoading";
let month = localDate().slice(0, 7);
let pickerYear;
let viewCounter = 0;
let scanRequest;
let photoURL;
let searchRequest;
let saving = false;
let receiptNoticeTimer;
let requestId;
let nextUnitGroup = 0;
let reviewNotice;
let moneyFormat;
let dayFormat;
let monthFormat;
let monthNameFormat;
let countFormat;
const draftKey = "shekel-receipt-draft";
const previewKey = "shekel-receipt-preview";

function applyTheme() {
  document.documentElement.dataset.theme = themePreference;
  $("theme").querySelector(`input[value="${themePreference}"]`).checked = true;
  document.querySelector('meta[name="theme-color"]').content =
    getComputedStyle(document.documentElement).getPropertyValue("--bg").trim();
}

function applyLanguage() {
  const locale = language === "he" ? "he-IL" : "en-IL";
  document.documentElement.lang = language;
  document.documentElement.dir = language === "he" ? "rtl" : "ltr";
  $("language").querySelector(`input[value="${language}"]`).checked = true;
  moneyFormat = new Intl.NumberFormat(locale, {style: "currency", currency: "ILS"});
  dayFormat = new Intl.DateTimeFormat(locale, {dateStyle: "medium", timeZone: "UTC"});
  monthFormat = new Intl.DateTimeFormat(locale, {year: "numeric", month: "long", timeZone: "UTC"});
  monthNameFormat = new Intl.DateTimeFormat(locale, {month: "long", timeZone: "UTC"});
  countFormat = new Intl.NumberFormat(locale, {maximumFractionDigits: 3});
  document.querySelectorAll("[data-t]").forEach((node) => { node.textContent = t(node.dataset.t); });
  document.querySelectorAll("[data-aria]").forEach((node) => node.setAttribute("aria-label", t(node.dataset.aria)));
  renderScanModels();
}

const money = (cents) => `<bdi>${moneyFormat.format(cents / 100)}</bdi>`;
const cents = (value) => Math.round(Number(value) * 100);
const showDate = (iso) => dayFormat.format(new Date(`${iso}T00:00:00Z`));
const safeCategory = (category) => [...categoryKeys, "discount", "adjustment"].includes(category) ? category : "other";
const bdi = (text) => `<bdi>${escapeHTML(text)}</bdi>`;
const barcodeText = (item) => item.barcode
  ? `<small class="item-barcode">${t("barcode")} · <bdi dir="ltr">${escapeHTML(item.barcode)}</bdi></small>` : "";
const quantityText = (item) => item.quantity_unit === "kg" ? `${bdi(item.quantity)} ${t("kgShort")}`
  : item.quantity_unit === "piece" ? `${bdi(item.quantity)} ${t("pieces")}` : `× ${bdi(item.quantity)}`;
const rateUnit = (item) => item.quantity_unit === "kg" ? t("perKg")
  : item.quantity_unit === "piece" ? t("perPiece") : t("unitPrice");

function printedRate(item) {
  return item.unit_price == null ? "" : `<small>${t("printedRate")} · ${money(item.unit_price)} ${rateUnit(item)}</small>`;
}

function receiptItemCount(items) {
  const count = items.filter((item) => item.name.trim() || (item.amount != null && item.amount !== "")).length;
  return count === 1 ? t("oneItemLine") : t("itemLines").replace("{count}", countFormat.format(count));
}

async function api(path, init) {
  const response = await fetch(path, init);
  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(body.error || "error");
  }
  return response.json();
}

function applyPreferences(preferences) {
  language = preferences.language;
  themePreference = preferences.theme;
  scanModel = preferences.scan_model;
  applyTheme();
  applyLanguage();
}

async function savePreference(name, value) {
  const settings = $("settings");
  settings.inert = true;
  message($("settings-status"));
  try {
    const preferences = await api("/api/settings", {
      method: "POST", headers: {...postHeaders, "Content-Type": "application/json"},
      body: JSON.stringify({[name]: value}),
    });
    const previousLanguage = language;
    applyPreferences(preferences);
    if (language !== previousLanguage) render();
  } catch {
    applyTheme();
    applyLanguage();
    message($("settings-status"), "settingsSaveError");
  } finally {
    settings.inert = false;
  }
}

function message(element, key) {
  element.textContent = key ? t(key) : "";
  element.hidden = !key;
}

function renderScanModels() {
  $("model-options").innerHTML = scanModels.map(({id, name, provider, configured}) =>
    `<label class="model-option">
      <input type="radio" name="scan-model" value="${escapeHTML(id)}" ${id === scanModel ? "checked" : ""}>
      <span><strong><bdi>${escapeHTML(name)}</bdi></strong>
        <span class="hint">${escapeHTML(t(id))}</span>
        ${configured ? "" : `<span class="model-setup">${t(provider === "Google" ? "googleKeyNeeded" : "mistralKeyNeeded")}</span>`}
      </span>
    </label>`).join("");
  message($("model-status"), scanModelsStatus);
  showScanModel();
}

function showScanModel() {
  const model = scanModels.find(({id}) => id === scanModel);
  $("scan-model-note").textContent = model
    ? t("scanPrivacy").replace("{provider}", `${model.provider} (${model.name})`)
    : t("privacy");
}

async function loadScanModels() {
  try {
    const data = await api("/api/scan/models");
    scanModels = data.models;
    if (!scanModels.some(({id}) => id === scanModel)) scanModel = data.default;
    scanModelsStatus = "";
  } catch {
    scanModelsStatus = "modelListError";
  }
  renderScanModels();
}

function empty(title, note, glyph) {
  return `<div class="empty"><span class="empty-icon">${icon(glyph)}</span><strong>${t(title)}</strong>${note ? `<p>${t(note)}</p>` : ""}</div>`;
}

function receiptRows(receipts) {
  if (!receipts.length) return empty("noReceipts", "firstReceipt", "receipt");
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
      ${receiptRows(data.receipts.slice(0, 5))}</section>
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
  const page = ["receipts", "products", "settings"].includes(location.hash.slice(1)) ? location.hash.slice(1) : "overview";
  $("page-title").textContent = t(page);
  $("month-toolbar").hidden = page === "products" || page === "settings";
  $("settings").hidden = page !== "settings";
  $("month-label").textContent = monthFormat.format(new Date(`${month}-01T00:00:00Z`));
  document.querySelectorAll("[data-nav]").forEach((node) => {
    if (node.dataset.nav === page) node.setAttribute("aria-current", "page");
    else node.removeAttribute("aria-current");
  });
  message($("page-error"));
  $("view").replaceChildren();
  if (page === "settings") return;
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
    $("view").innerHTML = page === "overview" ? dashboard(data) : `<section class="card recent"><h2>${t("receipts")}</h2>${receiptRows(data.receipts)}</section>`;
  } catch (error) {
    if (ticket === viewCounter) message($("page-error"), error.message);
  }
}

function shiftMonth(delta) {
  const shifted = new Date(`${month}-01T00:00:00Z`);
  shifted.setUTCMonth(shifted.getUTCMonth() + delta);
  if (shifted.getUTCFullYear() >= 1 && shifted.getUTCFullYear() <= 9999) {
    month = shifted.toISOString().slice(0, 7);
    render();
  }
}

function pickerMonth(number) {
  return `${String(pickerYear).padStart(4, "0")}-${String(number).padStart(2, "0")}`;
}

function updatePickerYear(year) {
  if (Number.isInteger(year) && year >= 1 && year <= 9999) pickerYear = year;
  $("picker-year").value = pickerYear;
  $("previous-year").disabled = pickerYear === 1;
  $("next-year").disabled = pickerYear === 9999;
  const now = localDate().slice(0, 7);
  for (const button of $("month-options").children) {
    const value = pickerMonth(button.dataset.month);
    button.setAttribute("aria-label", monthFormat.format(new Date(`${value}-01T00:00:00Z`)));
    button.setAttribute("aria-pressed", String(value === month));
    if (value === now) button.setAttribute("aria-current", "date");
    else button.removeAttribute("aria-current");
  }
}

function openMonthPicker() {
  $("month-options").innerHTML = Array.from({length: 12}, (_, index) => {
    const name = monthNameFormat.format(new Date(Date.UTC(2024, index, 1)));
    return `<button type="button" class="button month-option" data-month="${index + 1}">${escapeHTML(name)}</button>`;
  }).join("");
  updatePickerYear(Number(month.slice(0, 4)));
  monthPicker.showModal();
  $("month-options").querySelector('[aria-pressed="true"]').focus();
}

function selectMonth(value) {
  monthPicker.close();
  if (value !== month) {
    month = value;
    render();
  }
}

function resetEditor() {
  $("details").ticket = undefined;
  requestId = undefined;
  reviewNotice = undefined;
  scanRequest?.abort();
  scanRequest = undefined;
  delete editor.dataset.scanning;
  photoViewer.close();
  $("full-photo").removeAttribute("src");
  if (photoURL) URL.revokeObjectURL(photoURL);
  photoURL = undefined;
  $("photo-preview").removeAttribute("src");
  $("photo-stage").hidden = true;
  $("review").before($("photo-stage"));
  $("capture-options").hidden = true;
  $("review").hidden = true;
  $("details").hidden = true;
  $("details").replaceChildren();
  $("camera").value = "";
  $("upload").value = "";
  $("review").reset();
  $("items").replaceChildren();
  $("payments").replaceChildren();
  message($("scan-status"));
  message($("review-status"));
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
  const unitGroup = `item-unit-${nextUnitGroup++}`;
  const byWeight = item.quantity_unit === "kg";
  const option = (key) => `<option value="${key}" ${key === item.category ? "selected" : ""}>${t(key)}</option>`;
  row.innerHTML = `<div>
      <label class="item-name"><span>${t("name")}</span><span class="item-name-control">
        <textarea data-field="name" rows="1" maxlength="160" required dir="auto"></textarea>
      </span></label>
      ${barcodeText(item)}
      <input type="hidden" data-field="barcode" value="${escapeHTML(item.barcode)}">
    </div>
    <div class="item-measure">
      <div class="item-unit">
        <span id="${unitGroup}-label">${t("quantityUnit")}</span>
        <div class="settings-toggle" role="radiogroup" aria-labelledby="${unitGroup}-label">
          <label><input type="radio" name="${unitGroup}" data-field="quantity_unit" value="piece" aria-label="${t("pieces")}" ${byWeight ? "" : "checked"}><span aria-hidden="true">${t("pieceShort")}</span></label>
          <label><input type="radio" name="${unitGroup}" data-field="quantity_unit" value="kg" aria-label="${t("kilograms")}" ${byWeight ? "checked" : ""}><span aria-hidden="true">${t("kgShort")}</span></label>
        </div>
      </div>
      <label><span data-quantity-label></span><input data-field="quantity" type="number" inputmode="decimal" step=".001" min=".001" required value="${escapeHTML(item.quantity)}"></label>
    </div>
    <div class="item-prices">
      <label><span data-rate-label></span><input data-field="unit_price" type="number" inputmode="decimal" step=".01" min="0" value="${escapeHTML(item.unit_price)}"></label>
      <label><span>${t("lineDiscount")}</span><input data-field="discount" type="number" inputmode="decimal" step=".01" min="0" value="${escapeHTML(item.discount ?? 0)}"></label>
      <label><span>${t("finalPrice")}</span><input data-final-price type="number" inputmode="decimal" step=".01" min="0" required></label>
      <input type="hidden" data-field="amount" value="${escapeHTML(item.amount)}">
    </div>
    <div class="item-footer">
      <label><span>${t("category")}</span><select data-field="category"><option value="">${t("auto")}</option>${categoryKeys.map(option).join("")}</select></label>
      <button type="button" class="icon-button remove-item" data-remove aria-label="${t("remove")}" title="${t("remove")}"><i class="trash-icon" aria-hidden="true"></i></button>
    </div>`;
  const name = row.querySelector('[data-field="name"]');
  name.value = item.name ?? "";
  name.parentElement.dataset.value = name.value;
  name.addEventListener("input", () => { name.parentElement.dataset.value = name.value; });
  const amount = row.querySelector('[data-field="amount"]');
  const discount = row.querySelector('[data-field="discount"]');
  const rate = row.querySelector('[data-field="unit_price"]');
  const quantity = row.querySelector('[data-field="quantity"]');
  const finalPrice = row.querySelector("[data-final-price]");
  let defaultedQuantity = false;
  const updateFinalPrice = () => {
    finalPrice.value = amount.value === "" ? "" : ((cents(amount.value) - cents(discount.value)) / 100).toFixed(2);
  };
  const updateAmountFromRate = () => {
    if (rate.value === "" || quantity.value === "" || !rate.validity.valid || !quantity.validity.valid) return;
    amount.value = (Math.round(cents(rate.value) * Number(quantity.value)) / 100).toFixed(2);
    updateFinalPrice();
  };
  finalPrice.addEventListener("input", () => {
    amount.value = finalPrice.value === "" ? "" : ((cents(finalPrice.value) + cents(discount.value)) / 100).toFixed(2);
  });
  discount.addEventListener("input", updateFinalPrice);
  rate.addEventListener("input", updateAmountFromRate);
  quantity.addEventListener("input", () => {
    defaultedQuantity = false;
    updateAmountFromRate();
  });
  updateFinalPrice();
  const updateUnit = () => {
    const byWeight = row.querySelector('[data-field="quantity_unit"]:checked').value === "kg";
    if (byWeight && defaultedQuantity) {
      quantity.value = "";
      defaultedQuantity = false;
    } else if (!byWeight && quantity.value === "") {
      quantity.value = "1";
      defaultedQuantity = true;
    }
    row.querySelector("[data-quantity-label]").textContent = t(byWeight ? "weight" : "quantity");
    row.querySelector("[data-rate-label]").textContent = t(byWeight ? "pricePerKg" : "pricePerPiece");
  };
  row.querySelector(".item-unit").addEventListener("input", updateUnit);
  updateUnit();
  $("items").append(row);
  return row;
}

function addPayment(payment = {}) {
  const row = document.createElement("div");
  row.className = "payment-row";
  row.innerHTML = `<label><span>${t("paymentMethod")}</span><select data-payment-method>
      <option value="">${t("unspecifiedPayment")}</option>
      ${paymentMethods.map((method) => `<option value="${method}">${paymentName(method)}</option>`).join("")}
    </select></label>
    <label><span>${t("paymentAmount")}</span><input type="number" inputmode="decimal" min="0" step=".01" data-payment-amount></label>
    <button type="button" class="icon-button remove-item" data-remove-payment aria-label="${t("removePayment")}" title="${t("removePayment")}"><i class="trash-icon" aria-hidden="true"></i></button>`;
  row.querySelector("[data-payment-method]").value = payment.method ?? "";
  row.querySelector("[data-payment-amount]").value = payment.amount ?? "";
  $("payments").append(row);
  $("add-payment").disabled = $("payments").children.length >= maxPayments;
  return row;
}

function fillReceiptMetadata(metadata) {
  document.querySelectorAll("[data-receipt-field]").forEach((field) => {
    field.value = metadata[field.dataset.receiptField] ?? "";
  });
  $("add-payment").disabled = false;
  (metadata.payments ?? []).slice(0, maxPayments).forEach(addPayment);
  const panel = $("receipt-metadata");
  panel.open = [...panel.querySelectorAll("[data-receipt-field]")].some((field) => field.value !== "");
}

function openReview(draft = {}, notice = "", restoring = false) {
  requestId = draft.requestId ?? Array.from(crypto.getRandomValues(new Uint8Array(16)),
    (byte) => byte.toString(16).padStart(2, "0")).join("");
  reviewNotice = notice;
  $("capture-options").hidden = true;
  $("review-photo").append($("photo-stage"));
  $("review").hidden = false;
  $("editor-title").textContent = t("review");
  $("merchant").value = draft.merchant ?? "";
  $("date").value = draft.date ?? localDate();
  $("total").value = draft.total ?? "";
  $("discount").value = draft.discount ?? 0;
  fillReceiptMetadata(draft.metadata ?? {});
  (restoring || draft.items?.length ? draft.items : [undefined]).slice(0, 300).forEach(addItem);
  message($("scan-status"));
  message($("review-status"), reviewNotice);
  validateTotal();
  rememberDraft();
  rememberPreview();
}

function collect() {
  const metadata = Object.fromEntries([...document.querySelectorAll("[data-receipt-field]")]
    .filter((field) => field.value !== "").map((field) => [field.dataset.receiptField, field.value]));
  if ($("payments").children.length) {
    metadata.payments = [...$("payments").children].map((row) => ({
      method: row.querySelector("[data-payment-method]").value,
      amount: row.querySelector("[data-payment-amount]").value,
    }));
  }
  return {
    merchant: $("merchant").value, date: $("date").value, total: $("total").value, discount: $("discount").value || "0",
    requestId, metadata,
    items: [...$("items").children].map((row) => Object.fromEntries(
      [...row.querySelectorAll("[data-field]:not([type=radio]), [data-field]:checked")]
        .map((input) => [input.dataset.field, input.value || (input.dataset.field === "discount" ? "0" : "")])
    ))
  };
}

function rememberDraft() {
  try {
    sessionStorage.setItem(draftKey, JSON.stringify({...collect(), reviewNotice}));
  } catch {}
}

function rememberPreview() {
  const photo = $("photo-preview");
  if ($("review").hidden || !photo.naturalWidth) return;
  try {
    if (sessionStorage.getItem(previewKey)) return;
    const scale = Math.min(1, 1600 / Math.max(photo.naturalWidth, photo.naturalHeight));
    const canvas = document.createElement("canvas");
    canvas.width = Math.max(1, Math.round(photo.naturalWidth * scale));
    canvas.height = Math.max(1, Math.round(photo.naturalHeight * scale));
    canvas.getContext("2d").drawImage(photo, 0, 0, canvas.width, canvas.height);
    sessionStorage.setItem(previewKey, canvas.toDataURL("image/jpeg", .75).split(",")[1]);
  } catch {}
}

function clearDraft() {
  try {
    sessionStorage.removeItem(draftKey);
    sessionStorage.removeItem(previewKey);
  } catch {}
}

function restoreDraft() {
  let draft;
  try { draft = JSON.parse(sessionStorage.getItem(draftKey)); } catch {}
  if (!draft || !/^[a-f0-9]{32}$/.test(draft.requestId) || !Array.isArray(draft.items)
      || draft.items.some((item) => !item || typeof item !== "object")) return;
  openEditor(t("review"));
  const notices = ["partialScan", "unverifiedItems", "verificationUnavailable"];
  openReview(draft, notices.includes(draft.reviewNotice) ? draft.reviewNotice : "", true);
  try {
    const preview = sessionStorage.getItem(previewKey);
    if (preview) {
      const bytes = Uint8Array.from(atob(preview), (character) => character.charCodeAt(0));
      photoURL = URL.createObjectURL(new Blob([bytes], {type: "image/jpeg"}));
      $("photo-preview").src = photoURL;
    }
  } catch {}
}

function dismissEditor() {
  if (!$("review").hidden) clearDraft();
  editor.close();
}

function validateTotal() {
  const draft = collect();
  const count = receiptItemCount(draft.items);
  const countStatus = $("review-item-count");
  if (countStatus.textContent !== count) countStatus.textContent = count;
  const summary = $("validation");
  const expected = draft.items.reduce((sum, item) => sum + cents(item.amount) - cents(item.discount), 0) - cents(draft.discount);
  const diff = cents(draft.total) - expected;
  const complete = draft.total !== "" && draft.items.length > 0 && draft.items.every((item) => item.amount !== "");
  summary.classList.toggle("warn", complete && diff !== 0);
  summary.innerHTML = !complete ? t("waiting") : diff === 0 ? t("matched") :
    `${t("itemSubtotal")} · ${money(expected)}<br>${t("difference")} · <strong>${money(diff)}</strong>`;
  $("save").disabled = saving || !complete;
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
  editor.dataset.scanning = "";
  message($("scan-status"), "scanning");
  const controller = new AbortController();
  scanRequest = controller;
  const body = new FormData();
  body.append("receipt", photo);
  if (scanModel) body.append("model", scanModel);
  try {
    const draft = await api("/api/scan", {method: "POST", headers: postHeaders, body, signal: controller.signal});
    if (scanRequest !== controller || !editor.open) return;
    let notice = draft.scan_partial ? "partialScan" : "";
    if (draft.unverified_items) notice = "unverifiedItems";
    if (draft.verification_unavailable) notice = "verificationUnavailable";
    openReview(draft, notice);
  } catch (error) {
    if (controller.signal.aborted || !editor.open) return;
    message($("scan-status"));
    $("capture-options").hidden = false;
    message($("editor-error"), error.message);
  } finally {
    if (scanRequest === controller) {
      scanRequest = undefined;
      delete editor.dataset.scanning;
    }
  }
}

async function submit(event) {
  event.preventDefault();
  if (saving || $("save").disabled) return;
  saving = true;
  $("save").dataset.saving = "";
  $("save-label").textContent = t("savingReceipt");
  $("close").disabled = true;
  $("review").inert = true;
  validateTotal();
  message($("editor-error"));
  const draft = collect();
  try {
    await api("/api/receipts", {method: "POST", headers: {...postHeaders, "Content-Type": "application/json"}, body: JSON.stringify(draft)});
    dismissEditor();
    $("receipt-notice").textContent = t("savedReceipt");
    clearTimeout(receiptNoticeTimer);
    receiptNoticeTimer = setTimeout(() => { $("receipt-notice").textContent = ""; }, 4000);
    month = draft.date.slice(0, 7);
    if (location.hash === "#products") location.hash = "#receipts";
    else render();
  } catch (error) {
    message($("editor-error"), error.message);
    $("editor-error").scrollIntoView({block: "nearest"});
  } finally {
    saving = false;
    delete $("save").dataset.saving;
    $("save-label").textContent = t("save");
    $("close").disabled = false;
    $("review").inert = false;
    validateTotal();
  }
}

function receiptMetadata(metadata) {
  const rows = Object.entries(metadataLabels)
    .filter(([field]) => metadata[field] != null)
    .map(([field, label]) => {
      const value = metadata[field];
      const formatted = typeof value === "number" ? money(value) : bdi(value);
      return `<div><dt>${t(label).replace(" (₪)", "")}</dt><dd>${formatted}</dd></div>`;
    });
  const payments = (metadata.payments ?? []).map(({method, amount}) =>
    `<div><dt>${paymentName(method)}</dt><dd>${amount == null ? "—" : money(amount)}</dd></div>`);
  if (!rows.length && !payments.length) return "";
  return `<details class="receipt-fields saved-metadata" open><summary>${t("savedReceiptDetails")}</summary>
    ${rows.length ? `<dl class="receipt-data">${rows.join("")}</dl>` : ""}
    ${payments.length ? `<h3>${t("payments")}</h3><dl class="receipt-data">${payments.join("")}</dl>` : ""}
  </details>`;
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
        <p class="receipt-item-count">${icon("box")}${escapeHTML(receiptItemCount(result.items))}</p>
        ${receiptMetadata(result.metadata ?? {})}
        <div class="details-list">${result.items.map((item) => `<div class="money-row details-item">
          <span>${bdi(item.name)}${barcodeText(item)}<small>${quantityText(item)}</small>${printedRate(item)}</span>
          <span class="details-price"><strong>${money(item.amount - item.discount)}</strong>
            ${item.discount ? `<small>${t("afterLineDiscount")}</small><small>${t("lineTotal")} · ${money(item.amount)}</small>` : ""}</span>
        </div>`).join("")}
        ${result.discount ? `<div class="money-row"><span>${t("discount")}</span><strong>${money(-result.discount)}</strong></div>` : ""}
        ${result.adjustment ? `<div class="money-row"><span>${t("adjustment")}</span><strong>${money(result.adjustment)}</strong></div>` : ""}</div>`;
    } else {
      $("editor-title").textContent = button.dataset.name;
      target.innerHTML = `<h3>${t("history")}</h3><div class="details-list">${result.map((item) => `<div class="money-row details-item">
        <span>${bdi(item.merchant)}<small>${showDate(item.purchased_on)} · ${quantityText(item)}</small>${printedRate(item)}</span>
        <span class="details-price"><strong>${money(Math.round((item.amount - item.discount) / Number(item.quantity)))} ${rateUnit(item)}</strong>
          ${item.discount ? `<small>${t("afterLineDiscount")}</small>` : ""}</span>
      </div>`).join("")}</div>`;
    }
    target.hidden = false;
  } catch (error) {
    if (editor.open && target.ticket === ticket) message($("editor-error"), error.message);
  }
}

$("language").addEventListener("change", (event) => {
  savePreference("language", event.target.value);
});
$("theme").addEventListener("change", (event) => {
  savePreference("theme", event.target.value);
});
$("model-options").addEventListener("change", (event) => {
  if (event.target.name !== "scan-model") return;
  savePreference("scan_model", event.target.value);
});
$("previous").addEventListener("click", () => shiftMonth(-1));
$("next").addEventListener("click", () => shiftMonth(1));
$("month").addEventListener("click", openMonthPicker);
$("close-month-picker").addEventListener("click", () => monthPicker.close());
$("previous-year").addEventListener("click", () => updatePickerYear(pickerYear - 1));
$("next-year").addEventListener("click", () => updatePickerYear(pickerYear + 1));
$("picker-year").addEventListener("change", (event) => updatePickerYear(event.target.valueAsNumber));
$("picker-year").addEventListener("keydown", (event) => {
  if (event.key === "Enter") updatePickerYear(event.target.valueAsNumber);
});
$("month-options").addEventListener("click", (event) => {
  const button = event.target.closest("[data-month]");
  if (button) selectMonth(pickerMonth(button.dataset.month));
});
$("current-month").addEventListener("click", () => selectMonth(localDate().slice(0, 7)));
monthPicker.addEventListener("close", () => {
  if (!$("month-toolbar").hidden) $("month").focus({preventScroll: true});
});
monthPicker.addEventListener("click", (event) => {
  if (event.target !== monthPicker) return;
  const bounds = monthPicker.getBoundingClientRect();
  if (event.clientX < bounds.left || event.clientX > bounds.right
      || event.clientY < bounds.top || event.clientY > bounds.bottom) monthPicker.close();
});
$("view").addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (button?.matches("[data-receipt], [data-product]")) showDetails(button);
});
$("add").addEventListener("click", openCapture);
$("close").addEventListener("click", dismissEditor);
editor.addEventListener("cancel", (event) => {
  event.preventDefault();
  if (!saving) dismissEditor();
});
editor.addEventListener("close", resetEditor);
$("manual").addEventListener("click", () => { message($("editor-error")); openReview(); });
$("camera").addEventListener("change", (event) => scanFile(event.target));
$("upload").addEventListener("change", (event) => scanFile(event.target));
$("photo-preview").addEventListener("load", () => {
  if (!photoURL || !editor.open) return;
  $("photo-stage").hidden = false;
  rememberPreview();
});
$("open-photo").addEventListener("click", () => {
  if (!photoURL || photoViewer.open) return;
  photoViewer.classList.remove("actual-size");
  $("photo-zoom").dataset.t = "actualSize";
  $("photo-zoom").textContent = t("actualSize");
  $("full-photo").src = photoURL;
  photoViewer.showModal();
  $("photo-canvas").scrollTo(0, 0);
});
$("close-photo").addEventListener("click", () => photoViewer.close());
$("photo-zoom").addEventListener("click", (event) => {
  const key = photoViewer.classList.toggle("actual-size") ? "fitPhoto" : "actualSize";
  event.currentTarget.dataset.t = key;
  event.currentTarget.textContent = t(key);
  $("photo-canvas").scrollTo(0, 0);
});
$("add-item").addEventListener("click", () => {
  if ($("items").children.length >= 300) return;
  const row = addItem();
  row.classList.add("new-row");
  row.querySelector('[data-field="name"]').focus();
  validateTotal();
  rememberDraft();
});
$("items").addEventListener("click", (event) => {
  const remove = event.target.closest("[data-remove]");
  if (!remove) return;
  const row = remove.closest(".item");
  const neighbor = row.nextElementSibling || row.previousElementSibling;
  row.remove();
  (neighbor?.querySelector("[data-remove]") || $("add-item")).focus();
  validateTotal();
  rememberDraft();
});
$("add-payment").addEventListener("click", () => {
  if ($("payments").children.length >= maxPayments) return;
  const row = addPayment();
  row.classList.add("new-row");
  row.querySelector("select").focus();
  rememberDraft();
});
$("payments").addEventListener("click", (event) => {
  const remove = event.target.closest("[data-remove-payment]");
  if (!remove) return;
  const row = remove.closest(".payment-row");
  const neighbor = row.nextElementSibling || row.previousElementSibling;
  row.remove();
  $("add-payment").disabled = false;
  (neighbor?.querySelector("[data-remove-payment]") || $("add-payment")).focus();
  rememberDraft();
});
$("review").addEventListener("input", () => {
  validateTotal();
  rememberDraft();
});
$("review").addEventListener("invalid", (event) => {
  const panel = event.target.closest(".receipt-fields");
  if (panel) panel.open = true;
}, true);
$("review").addEventListener("submit", submit);
window.addEventListener("hashchange", render);
try {
  applyPreferences(await api("/api/settings"));
} catch {
  applyTheme();
  applyLanguage();
  message($("settings-status"), "settingsLoadError");
}
render();
loadScanModels();
restoreDraft();
if ("serviceWorker" in navigator) navigator.serviceWorker.register("/sw.js").catch(() => {});
