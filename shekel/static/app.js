import { installPullToRefresh } from "./pull-to-refresh.js";

const en = {
  launchLoading: "Loading…", launchSlow: "Taking longer than expected.", launchReload: "Reload",
  launchFailed: "Could not open Shekel Tracker.",
  importFile: "Import PDF or email", pasteEmail: "Paste receipt email", emailBody: "Receipt email text", importEmail: "Import email",
  importingReceipt: "Reading your digital receipt…", invalid_import: "Choose a PDF or saved email (.eml), or paste the email text.",
  invalid_pdf_import: "Choose a valid PDF receipt.", invalid_email_import: "Enter receipt email text or choose a saved email with a readable receipt.",
  import_multiple_attachments: "This email has several receipt attachments. Upload each receipt separately.",
  duplicate_import: "Possible duplicate. This receipt may already be saved.", saveImportAnyway: "Save as a separate receipt",
  compareProducts: "Compare supermarkets", noComparableProducts: "No products purchased at multiple supermarkets",
  oneComparisonStore: "1 store", comparisonStoreCount: "{count} stores",
  oneProductPurchase: "1 purchase", productPurchaseCount: "{count} purchases",
  differentPriceUnits: "A best price is shown when two stores use the same known unit.",
  linkProducts: "Link products", unlinkProducts: "Remove link", confirmProductLink: "Confirm link",
  productLinkName: "Name in the Products list",
  invalid_product_link_name: "Choose one of the displayed product names.",
  product_link_exists: "These products were already linked. Reopen the comparison to see the saved name.",
  suggestedProductLinks: "Possible product matches", reviewProductLink: "Review match", dismissProductLink: "Dismiss",
  searchProductToLink: "Search by product name or barcode", noProductLinksFound: "No other products found.",
  confirmSameProduct: "Confirm that these are the same product. Purchases from both groups will appear together.",
  linkedProducts: "Saved product links", productLinked: "Products linked.", productUnlinked: "Link removed.",
  invalid_product_link: "Choose another product to link.", product_unavailable: "This product is no longer available.",
  recordedLow: "Historical low", priceAlerts: "Price alerts", noPriceAlerts: "No price changes match your alert settings yet.",
  markPriceAlertsRead: "Mark all as read", notifyWhen: "Notify when prices",
  priceIncreases: "Increase", priceDecreases: "Decrease", priceThreshold: "Minimum change (%)",
  priceMinPurchases: "Minimum purchases in 90 days", priceAlertSettingsHint: "Alerts appear in the tracker and compare prices for the same product, store, and unit.",
  saveAlertSettings: "Save alert settings", alertSettingsSaved: "Alert settings saved.",
  invalid_alert_settings: "Use a percentage from 1 to 100 and a purchase count from 2 to 30.",
  newPriceAlerts: "New price alerts", showAllPriceAlerts: "Show older alerts",
  overview: "Overview", receipts: "Receipts", products: "Products", navigation: "Navigation",
  storesNav: "Stores", noSavedStores: "No stores yet", loadingStore: "Loading purchases…",
  viewReceipt: "View receipt", retry: "Try again",
  shopping: "Shopping list", shoppingNav: "List", shoppingProduct: "Product name or barcode",
  shoppingItems: "Items on your list", shoppingProgress: "{checked} of {total} checked", shoppingBasket: "Basket estimate",
  shoppingQuantity: "Quantity", shoppingUnit: "Unit", shoppingKg: "Kilograms",
  shoppingAdd: "Add to list", shoppingEdit: "Edit item", shoppingSave: "Save item",
  shoppingRemove: "Remove item", shoppingMatched: "Using receipt history",
  shoppingNoMatch: "Choose a matching product to use its receipt prices.",
  shoppingEmpty: "Add items to compare stores.", shoppingDone: "All items are checked.",
  shoppingLoading: "Loading the shopping list…", shoppingCheapest: "Cheapest basket",
  shoppingPartial: "Partial basket estimate", shoppingNoEstimate: "No recent prices for these items.",
  shoppingOneStop: "Best one-stop option", shoppingSavings: "Save {amount} by splitting the basket",
  shoppingNoOneStop: "No store has a recent price for every item.",
  shoppingMissing: "No recent price", shoppingStale: "Latest price is older than 60 days",
  shoppingCoverage: "{covered} of {total} items priced", shoppingRank: "Store ranking",
  shoppingNoStores: "Save receipts to compare stores.",
  shoppingBasis: "Estimates use saved receipts and include item discounts. Stock and today’s prices can vary.",
  shoppingLatest: "Latest price paid", shoppingEstimate: "Estimated unit price", shoppingRange: "Observed range",
  shoppingSingleDate: "Only one purchase date recorded",
  shoppingSamePrice: "Same estimate at {stores}", shoppingPriceHistory: "Price history",
  shoppingIncreased: "Up", shoppingDecreased: "Down", shoppingUnchanged: "Unchanged",
  invalid_shopping_item: "Enter a product name and unit.",
  invalid_shopping_quantity: "Use a positive whole number for pieces or up to three decimals for kilograms.",
  shopping_item_missing: "This list item has been removed.",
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
  month: "Month", spending: "Monthly spending",
  chooseMonth: "Choose month", months: "Months", year: "Year", currentMonth: "This month",
  previousYear: "Previous year", nextYear: "Next year",
  receiptDetails: "Store and receipt details", receiptSummary: "Totals and payment", taxDetails: "Subtotal and tax",
  savedReceiptDetails: "Store, receipt and payment details",
  savedReceiptTotal: "Receipt total", itemsSubtotal: "Items subtotal",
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
  stores: "Supermarket spending", recent: "Recent receipts", viewAll: "View all",
  noCategories: "No categories yet", noStores: "No supermarket spending yet", noReceipts: "No receipts yet",
  noReceiptsInMonth: "No receipts for this month", allDates: "All dates", receiptDates: "Receipt dates",
  noReceiptsInMonthHint: "Choose another month or select All dates.",
  firstReceipt: "Add a receipt to see it here.", noReport: "Spending appears after you save a receipt.",
  lineItems: "Line items", addItem: "Add item", date: "Purchase date", store: "Supermarket",
  oneItemLine: "1 line item", itemLines: "{count} line items",
  receiptTotal: "Receipt total (₪)", receiptDiscount: "Receipt-wide discount (₪)", name: "Product name",
  barcode: "Barcode", invalid_barcode: "The item barcode contains an unsupported character or is too long.",
  quantity: "Quantity", finalPrice: "Total", lineDiscount: "Discount", category: "Category",
  quantityUnit: "Sold by", pieces: "Pieces", pieceShort: "pcs", kilograms: "Kilograms",
  weight: "Weight (kg)", printedRate: "Base price", pricePerPiece: "Unit",
  pricePerKg: "Per kg", perPiece: "per piece", perKg: "per kg",
  kgShort: "kg", lineTotal: "Line total",
  auto: "Automatic", remove: "Remove item", save: "Save receipt", close: "Close",
  captureTitle: "Scan a receipt", captureNote: "Use a clear photo with the entire receipt in view.",
  take: "Take photo", upload: "Upload photo", manual: "Enter manually",
  privacy: "The selected provider reads the receipt. Saving keeps the reviewed data and a compressed photo.",
  attachPhoto: "Attach receipt photo", replacePhoto: "Replace receipt photo",
  scanPrivacy: "{provider} reads the receipt. Shekel Tracker saves the reviewed data.",
  scanning: "Scanning your receipt…", review: "Review receipt",
  viewPhoto: "View full photo", receiptPhoto: "Receipt photo", actualSize: "Actual size", fitPhoto: "Fit to screen",
  scanHint: "Reading the items, prices, and totals. This can take a moment.",
  savingReceipt: "Saving receipt…", savedReceipt: "Receipt saved",
  editReceipt: "Edit receipt", saveChanges: "Save changes", updatedReceipt: "Receipt updated",
  not_found: "This receipt is no longer available.",
  cancel: "Cancel", deleteReceipt: "Delete receipt", deletingReceipt: "Deleting receipt…",
  deleteReceiptHelp: "This permanently removes the receipt and its items from your tracker.",
  deleteReceiptFailed: "The receipt could not be deleted. Try again.", deletedReceipt: "Receipt deleted",
  trackerData: "Tracker data", deleteAllData: "Delete all data", deletingAllData: "Deleting all data…",
  deleteAllDataHelp: "This permanently deletes all saved receipts, products, price history, and budgets from the active tracker. Your language, theme, and scan model will reset to their defaults.",
  deleteAllDataFailed: "The tracker data could not be deleted. Try again.", deletedAllData: "All tracker data deleted",
  partialScan: "Only part of the receipt could be read. Check the extracted details and fill in anything missing before saving.",
  unverifiedItems: "Some item lines could not be confirmed. Compare the list with the receipt and add any missing items before saving.",
  verificationUnavailable: "The second scan could not finish. Check each item name and line against the receipt before saving.",
  matched: "Line items and discounts match the receipt total.",
  waiting: "Enter the receipt total and the item totals to check the difference.",
  difference: "Difference from receipt total", itemSubtotal: "Calculated total",
  noProducts: "No matching products", allCategories: "All categories",
  invalid_category: "Choose a product category.",
  productHint: "Search previously purchased products to see their price history.",
  search: "Search products", history: "Price history", unitPrice: "Per unit", adjustment: "Adjustment", discount: "Discounts",
  comparison: "Spending comparison", compareWith: "Compare with", change: "Difference",
  monthlyTrend: "Spending trend", noComparisonData: "No spending recorded for these months.",
  trendRange: "Spending trend range", trendSixMonths: "6 months", trendOneYear: "1 year",
  trendTwoYears: "2 years", trendFiveYears: "5 years", trendAllTime: "All time",
  trendScroll: "Scroll for more months",
  noSavedReceipts: "No saved receipts", noTrendReceipts: "No receipts were saved in this period.",
  monthlyTripCount: "{count} trips", monthlyOneTrip: "1 trip", compactAverage: "{amount} per trip",
  comparisonCategories: "By category", comparisonStores: "By supermarket",
  budgets: "Monthly budgets", overall: "Overall", setBudgets: "Set budget limits", editBudgets: "Edit budget limits",
  saveBudgets: "Save limits", savingBudgets: "Saving limits…",
  noBudgets: "No limits set for this month.", budgetsSaved: "Budget limits saved.",
  overallLimit: "Overall limit", categoryLimits: "Category limits", addBudgetCategory: "Add a category",
  chooseBudgetCategory: "Choose a category", removeBudgetCategory: "Remove {category} limit",
  budgetHelp: "Leave the overall limit blank to clear it.",
  budgetCategoryHelp: "Category spending includes line discounts. Receipt-wide discounts and adjustments apply to the overall budget.",
  invalid_budget: "Budget limits must be positive amounts with up to two decimal places.",
  on_track: "On track", approaching: "Approaching limit", reached: "At limit", exceeded: "Over limit",
  latestPrices: "Store comparison", unknownUnit: "Unspecified unit",
  lowestPrice: "Best recent price", aboveLowest: "{amount} more",
  productPreviousPrice: "Previous purchase", productFirstPrice: "First recorded purchase",
  priceHint: "Latest purchase at each store, after item discounts.",
  noPrices: "No price history found",
  produce: "Produce", dairy: "Dairy & eggs", bakery: "Bakery", protein: "Meat, poultry & fish",
  pantry: "Pantry, bakery & prepared foods", drinks: "Drinks", household: "Household & personal care", other: "Other",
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
  invalid_merchant: "Enter a supermarket name.", invalid_date: "Enter a valid purchase date in dd/mm/yyyy format.",
  invalid_purchase_time: "Enter the time in 24-hour format (HH:MM).",
  invalid_receipt_details: "Check the length and format of the receipt details.",
  invalid_payment: "Check the payment entries.",
  invalid_money: "Enter non-negative amounts with up to two decimal places.",
  invalid_items: "Enter between 1 and 300 line items.", invalid_name: "Enter a name for every item.",
  requiredField: "Required.", requiredItem: "Add at least one item before saving.",
  invalid_quantity: "Enter a positive quantity with up to three decimal places.",
  invalid_quantity_unit: "Choose pieces, kilograms, or unspecified for the item.",
  invalid_discount: "A discount cannot exceed the amount it applies to."
};
const he = {
  launchLoading: "בטעינה…", launchSlow: "הטעינה נמשכת יותר מהצפוי.", launchReload: "לטעון מחדש",
  launchFailed: "לא ניתן לפתוח את מעקב הקניות.",
  importFile: "ייבוא PDF או דוא״ל", pasteEmail: "הדבקת קבלה מדוא״ל", emailBody: "טקסט הקבלה מהדוא״ל", importEmail: "ייבוא דוא״ל",
  importingReceipt: "הקבלה הדיגיטלית נקראת…", invalid_import: "יש לבחור קובץ PDF או הודעת דוא״ל שמורה (.eml), או להדביק את תוכן ההודעה.",
  invalid_pdf_import: "יש לבחור קבלה בקובץ PDF תקין.", invalid_email_import: "יש להזין טקסט קבלה או לבחור הודעת דוא״ל שמורה שמכילה קבלה.",
  import_multiple_attachments: "בהודעה מצורפים כמה מסמכים. יש להעלות כל קבלה בנפרד.",
  duplicate_import: "ייתכן שזו כפילות. הקבלה הזו אולי כבר שמורה.", saveImportAnyway: "שמירה כקבלה נפרדת",
  compareProducts: "השוואת סופרמרקטים", noComparableProducts: "לא נמצאו מוצרים שנקנו ביותר מסופרמרקט אחד",
  oneComparisonStore: "חנות אחת", comparisonStoreCount: "{count} חנויות",
  oneProductPurchase: "קנייה אחת", productPurchaseCount: "{count} קניות",
  differentPriceUnits: "המחיר המשתלם ביותר מוצג כששתי חנויות משתמשות באותה יחידת מידה ידועה.",
  linkProducts: "קישור מוצרים", unlinkProducts: "הסרת קישור", confirmProductLink: "אישור קישור",
  productLinkName: "השם שיופיע ברשימת המוצרים",
  invalid_product_link_name: "יש לבחור באחד משמות המוצרים שמוצגים.",
  product_link_exists: "המוצרים כבר קושרו. יש לפתוח שוב את ההשוואה כדי לראות את השם שנשמר.",
  suggestedProductLinks: "התאמות אפשריות בין מוצרים", reviewProductLink: "בדיקת התאמה", dismissProductLink: "הסתרת הצעה",
  searchProductToLink: "חיפוש לפי שם מוצר או ברקוד", noProductLinksFound: "לא נמצאו מוצרים נוספים.",
  confirmSameProduct: "יש לאשר שמדובר באותו מוצר. הקניות משתי הקבוצות יוצגו יחד.",
  linkedProducts: "קישורי מוצרים שמורים", productLinked: "המוצרים קושרו.", productUnlinked: "הקישור הוסר.",
  invalid_product_link: "יש לבחור מוצר אחר לקישור.", product_unavailable: "המוצר הזה אינו זמין עוד.",
  recordedLow: "השפל שנרשם", priceAlerts: "התראות מחיר", noPriceAlerts: "עדיין אין שינויי מחיר שמתאימים להגדרות ההתראה.",
  markPriceAlertsRead: "סימון הכול כנקרא", notifyWhen: "שליחת התראה כשהמחירים",
  priceIncreases: "עולים", priceDecreases: "יורדים", priceThreshold: "שינוי מזערי (%)",
  priceMinPurchases: "מינימום קניות ב־90 יום", priceAlertSettingsHint: "ההתראות מופיעות במעקב ומשוות מחירים של אותו מוצר, חנות ויחידת מידה.",
  saveAlertSettings: "שמירת הגדרות התראה", alertSettingsSaved: "הגדרות ההתראה נשמרו.",
  invalid_alert_settings: "יש להזין אחוז בין 1 ל־100 ומספר קניות בין 2 ל־30.",
  newPriceAlerts: "התראות מחיר חדשות", showAllPriceAlerts: "הצגת התראות קודמות",
  overview: "סקירה", receipts: "קבלות", products: "מוצרים", navigation: "ניווט",
  storesNav: "חנויות", noSavedStores: "אין עדיין חנויות", loadingStore: "טוען קניות…",
  viewReceipt: "הצגת קבלה", retry: "ניסיון נוסף",
  shopping: "רשימת קניות", shoppingNav: "רשימה", shoppingProduct: "שם מוצר או ברקוד",
  shoppingItems: "פריטים ברשימה", shoppingProgress: "{checked} מתוך {total} סומנו", shoppingBasket: "אומדן לסל",
  shoppingQuantity: "כמות", shoppingUnit: "יחידת מידה", shoppingKg: "קילוגרמים",
  shoppingAdd: "הוספה לרשימה", shoppingEdit: "עריכת פריט", shoppingSave: "שמירת פריט",
  shoppingRemove: "הסרת פריט", shoppingMatched: "מבוסס על היסטוריית הקבלות",
  shoppingNoMatch: "כדי להשתמש במחירי הקבלות, יש לבחור מוצר תואם.",
  shoppingEmpty: "אפשר להוסיף פריטים כדי להשוות בין חנויות.", shoppingDone: "כל הפריטים סומנו.",
  shoppingLoading: "רשימת הקניות נטענת…", shoppingCheapest: "הסל הזול ביותר",
  shoppingPartial: "אומדן לסל חלקי", shoppingNoEstimate: "אין מחירים עדכניים לפריטים האלה.",
  shoppingOneStop: "האפשרות הזולה בחנות אחת", shoppingSavings: "חיסכון של {amount} בפיצול הקנייה",
  shoppingNoOneStop: "אין חנות עם מחיר עדכני לכל הפריטים.",
  shoppingMissing: "אין מחיר עדכני", shoppingStale: "המחיר האחרון נרשם לפני יותר מ־60 יום",
  shoppingCoverage: "מחיר זמין ל־{covered} מתוך {total} פריטים", shoppingRank: "דירוג חנויות",
  shoppingNoStores: "אפשר לשמור קבלות כדי להשוות בין חנויות.",
  shoppingBasis: "האומדנים מבוססים על קבלות שמורות וכוללים הנחות לפריט. המחירים והמלאי עשויים להשתנות.",
  shoppingLatest: "המחיר האחרון ששולם", shoppingEstimate: "מחיר משוער ליחידה", shoppingRange: "טווח מחירים שנרשם",
  shoppingSingleDate: "נרשמה קנייה בתאריך אחד בלבד",
  shoppingSamePrice: "אותו אומדן גם ב־{stores}", shoppingPriceHistory: "היסטוריית מחירים",
  shoppingIncreased: "עלייה", shoppingDecreased: "ירידה", shoppingUnchanged: "ללא שינוי",
  invalid_shopping_item: "יש להזין שם מוצר ויחידת מידה.",
  invalid_shopping_quantity: "יש להזין מספר שלם חיובי ליחידות, או עד שלוש ספרות אחרי הנקודה לקילוגרמים.",
  shopping_item_missing: "הפריט הזה הוסר מהרשימה.",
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
  month: "חודש", spending: "הוצאות חודשיות",
  chooseMonth: "בחירת חודש", months: "חודשים", year: "שנה", currentMonth: "החודש הנוכחי",
  previousYear: "שנה קודמת", nextYear: "שנה הבאה",
  receiptDetails: "פרטי החנות והקבלה", receiptSummary: "סכומים ותשלום", taxDetails: "סכום ביניים ומע״מ",
  savedReceiptDetails: "פרטי החנות, הקבלה והתשלום",
  savedReceiptTotal: "סך הקבלה", itemsSubtotal: "סך הפריטים",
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
  stores: "הוצאות לפי סופרמרקט", recent: "קבלות אחרונות", viewAll: "לכל הקבלות",
  noCategories: "אין קטגוריות עדיין", noStores: "אין עדיין הוצאות בסופרמרקטים", noReceipts: "אין קבלות עדיין",
  noReceiptsInMonth: "אין קבלות בחודש שנבחר", allDates: "כל התאריכים", receiptDates: "תאריכי קבלות",
  noReceiptsInMonthHint: "אפשר לבחור חודש אחר או להציג את כל התאריכים.",
  firstReceipt: "אפשר להוסיף קבלה והיא תופיע כאן.", noReport: "ההוצאות יופיעו לאחר שמירת קבלה.",
  lineItems: "פריטים", addItem: "הוספת פריט", date: "תאריך קנייה", store: "סופרמרקט",
  oneItemLine: "שורת פריט אחת", itemLines: "{count}  פריטים",
  receiptTotal: "סך הקבלה (₪)", receiptDiscount: "הנחה לכל הקבלה (₪)", name: "שם המוצר",
  barcode: "ברקוד", invalid_barcode: "ברקוד הפריט מכיל תו לא נתמך או ארוך מדי.",
  quantity: "כמות", finalPrice: "סך הכל (₪)", lineDiscount: "הנחה", category: "קטגוריה",
  quantityUnit: "אופן מכירה", pieces: "יחידות", pieceShort: "יח'", kilograms: "קילוגרמים",
  weight: "משקל (ק״ג)", printedRate: "מחיר בסיס", pricePerPiece: "יחידה",
  pricePerKg: "ק״ג", perPiece: "ליחידה", perKg: "לק״ג",
  kgShort: "ק״ג", lineTotal: "סה״כ שורה",
  auto: "אוטומטית", remove: "הסרת פריט", save: "שמירת קבלה", close: "סגירה",
  captureTitle: "סריקת קבלה", captureNote: "כדאי לצלם תמונה חדה שבה רואים את כל הקבלה.",
  take: "צילום תמונה", upload: "העלאת תמונה", manual: "הזנה ידנית",
  privacy: "הספק שנבחר קורא את הקבלה. השמירה כוללת את הנתונים שנבדקו ותמונה דחוסה של הקבלה.",
  attachPhoto: "צירוף תמונת קבלה", replacePhoto: "החלפת תמונת קבלה",
  scanPrivacy: "הקבלה נשלחת אל {provider}. Shekel Tracker שומרת את הנתונים לאחר הבדיקה.",
  scanning: "הקבלה נסרקת…", review: "בדיקת קבלה",
  viewPhoto: "צפייה בתמונה המלאה", receiptPhoto: "תמונת הקבלה", actualSize: "גודל מקורי", fitPhoto: "התאמה למסך",
  scanHint: "השירות קורא את הפריטים, המחירים והסכומים. זה עשוי לקחת רגע.",
  savingReceipt: "הקבלה נשמרת…", savedReceipt: "הקבלה נשמרה",
  editReceipt: "עריכת קבלה", saveChanges: "שמירת שינויים", updatedReceipt: "הקבלה עודכנה",
  not_found: "הקבלה הזו אינה זמינה עוד.",
  cancel: "ביטול", deleteReceipt: "מחיקת קבלה", deletingReceipt: "הקבלה נמחקת…",
  deleteReceiptHelp: "פעולה זו תמחק לצמיתות את הקבלה ואת הפריטים שלה מהמעקב.",
  deleteReceiptFailed: "לא ניתן היה למחוק את הקבלה. כדאי לנסות שוב.", deletedReceipt: "הקבלה נמחקה",
  trackerData: "נתוני המעקב", deleteAllData: "מחיקת כל הנתונים", deletingAllData: "כל הנתונים נמחקים…",
  deleteAllDataHelp: "פעולה זו תמחק לצמיתות את כל הקבלות, המוצרים, היסטוריית המחירים והתקציבים מהמעקב הפעיל. השפה, ערכת הצבעים ומודל הסריקה יחזרו לברירות המחדל.",
  deleteAllDataFailed: "לא ניתן היה למחוק את נתוני המעקב. כדאי לנסות שוב.", deletedAllData: "כל נתוני המעקב נמחקו",
  partialScan: "רק חלק מהקבלה נקרא. יש לבדוק את הפרטים שנקלטו ולהשלים את החסר לפני השמירה.",
  unverifiedItems: "לא ניתן היה לאמת חלק משורות הפריטים. יש להשוות לקבלה ולהשלים את הפריטים החסרים לפני השמירה.",
  verificationUnavailable: "הסריקה הנוספת לא הושלמה. יש להשוות את שמות הפריטים ואת השורות לקבלה לפני השמירה.",
  matched: "סכום הפריטים לאחר ההנחות תואם לסך הקבלה.",
  waiting: "יש להזין את סך הקבלה ואת סכומי הפריטים כדי לבדוק את ההפרש.",
  difference: "הפרש מסך הקבלה", itemSubtotal: "סכום מחושב",
  noProducts: "לא נמצאו מוצרים מתאימים", allCategories: "כל הקטגוריות",
  invalid_category: "יש לבחור קטגוריית מוצרים.",
  productHint: "חיפוש במוצרים שנרכשו להצגת היסטוריית מחירים.",
  search: "חיפוש מוצרים", history: "היסטוריית מחירים", unitPrice: "ליחידה", adjustment: "התאמה", discount: "הנחות",
  comparison: "השוואת הוצאות", compareWith: "השוואה מול", change: "הפרש",
  monthlyTrend: "מגמת הוצאות", noComparisonData: "לא נרשמו הוצאות בחודשים האלה.",
  trendRange: "טווח מגמת ההוצאות", trendSixMonths: "6 חודשים", trendOneYear: "שנה",
  trendTwoYears: "שנתיים", trendFiveYears: "5 שנים", trendAllTime: "כל התקופה",
  trendScroll: "גללו כדי לראות חודשים נוספים",
  noSavedReceipts: "אין קבלות שמורות", noTrendReceipts: "לא נשמרו קבלות בתקופה הזו.",
  monthlyTripCount: "{count} קניות", monthlyOneTrip: "קנייה אחת", compactAverage: "{amount} לקנייה",
  comparisonCategories: "לפי קטגוריה", comparisonStores: "לפי סופרמרקט",
  budgets: "תקציבים חודשיים", overall: "כללי", setBudgets: "הגדרת מסגרות תקציב", editBudgets: "עריכת מסגרות תקציב",
  saveBudgets: "שמירת מסגרות", savingBudgets: "המסגרות נשמרות…",
  noBudgets: "טרם הוגדרו מסגרות לחודש זה.", budgetsSaved: "מסגרות התקציב נשמרו.",
  overallLimit: "מסגרת כללית", categoryLimits: "מסגרות לפי קטגוריה", addBudgetCategory: "הוספת קטגוריה",
  chooseBudgetCategory: "בחירת קטגוריה", removeBudgetCategory: "הסרת מסגרת עבור {category}",
  budgetHelp: "כדי להסיר את המסגרת הכללית, יש להשאיר את הסכום ריק.",
  budgetCategoryHelp: "הוצאות לפי קטגוריה כוללות הנחות לפריט. הנחות והתאמות לכל הקבלה חלות על התקציב הכללי.",
  invalid_budget: "יש להזין סכום חיובי עם עד שתי ספרות אחרי הנקודה.",
  on_track: "בתוך התקציב", approaching: "מתקרב למסגרת", reached: "הגעה למסגרת", exceeded: "חריגה מהמסגרת",
  latestPrices: "השוואת מחירים בין חנויות", unknownUnit: "יחידת מידה לא צוינה",
  lowestPrice: "המחיר האחרון המשתלם ביותר", aboveLowest: "{amount} יותר",
  productPreviousPrice: "הקנייה הקודמת", productFirstPrice: "קנייה ראשונה שנרשמה",
  priceHint: "הקנייה האחרונה בכל חנות, אחרי הנחות לפריט.",
  noPrices: "לא נמצאה היסטוריית מחירים",
  produce: "פירות וירקות", dairy: "חלב וביצים", bakery: "לחמים ומאפים", protein: "בשר, עוף ודגים",
  pantry: "מזווה, מאפים ואוכל מוכן", drinks: "משקאות", household: "בית וטיפוח", other: "אחר",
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
  invalid_merchant: "יש להזין תאריך קנייה תקין בתבנית dd/mm/yyyy.",
  invalid_purchase_time: "יש להזין שעה בפורמט 24 שעות (HH:MM).",
  invalid_receipt_details: "יש לבדוק את האורך והתבנית של פרטי הקבלה.",
  invalid_payment: "יש לבדוק את פרטי התשלומים.",
  invalid_money: "יש להזין סכומים חיוביים או אפס ועד שתי ספרות אחרי הנקודה.",
  invalid_items: "יש להזין בין פריט אחד ל־300 פריטים.", invalid_name: "יש להזין שם לכל פריט.",
  requiredField: "שדה חובה.", requiredItem: "יש להוסיף לפחות פריט אחד לפני השמירה.",
  invalid_quantity: "יש להזין כמות חיובית ועד שלוש ספרות אחרי הנקודה.",
  invalid_quantity_unit: "יש לבחור יחידות, קילוגרמים או לא צוין.",
  invalid_discount: "ההנחה לא יכולה לעלות על הסכום שעליו היא חלה."
};

const $ = (id) => document.getElementById(id);
const editor = $("editor");
const deleteDialog = $("delete-dialog");
const photoViewer = $("photo-viewer");
const monthPicker = $("month-picker");
const budgetDialog = $("budget-dialog");
const categoryKeys = ["produce", "dairy", "protein", "pantry", "snacks", "household"];
const legacyCategoryGroups = new Map([
  ["bakery", "pantry"], ["deli", "pantry"], ["drinks", "pantry"], ["frozen", ""], ["other", ""],
  ["baby_pets", "household"], ["cleaning", "household"], ["personal_care", "household"],
  ["disposables", "household"],
]);
const categoryColors = {
  produce: "#199d81", dairy: "#5e73dd", protein: "#d64d6b",
  pantry: "#9f5dcc", snacks: "#d652aa", household: "#828729",
};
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
let receiptMonth = null;
let comparisonMonth;
let pickerYear;
let monthPickerTrigger;
let viewCounter = 0;
let scanRequest;
let photoURL;
let photoAttachment;
let hasSavedPhoto = false;
let searchRequest;
let saving = false;
let deletion;
let receiptNoticeTimer;
let requestId;
let importFingerprint;
let importConfirmation;
let comparableProducts = false;
let productCategory = "";
let nextUnitGroup = 0;
let nextFieldError = 0;
let reviewSaveAttempted = false;
let reviewNotice;
let moneyFormat;
let signedMoneyFormat;
let monthFormat;
let monthNameFormat;
let chartMonthFormat;
let chartMoneyFormat;
let shortMonthFormat;
let countFormat;
let trendObserver;
const draftKey = "shekel-receipt-draft";
const previewKey = "shekel-receipt-preview";
const dashboardPanelsKey = "shekel-dashboard-panels";
const trendRanges = {"6m": "trendSixMonths", "1y": "trendOneYear", "2y": "trendTwoYears", "5y": "trendFiveYears", all: "trendAllTime"};
const panelState = {comparisonDetail: null, savedReceiptDetails: false, trendRange: "6m"};
try {
  const saved = JSON.parse(localStorage.getItem(dashboardPanelsKey));
  panelState.comparisonDetail = saved?.comparisonDetail ?? null;
  panelState.savedReceiptDetails = saved?.savedReceiptDetails === true;
  if (Object.hasOwn(trendRanges, saved?.trendRange)) panelState.trendRange = saved.trendRange;
} catch {}

function rememberPanelState() {
  try { localStorage.setItem(dashboardPanelsKey, JSON.stringify(panelState)); } catch {}
}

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
  const launch = $("app-launch");
  if (launch) launch.dataset.failure = t("launchFailed");
  $("language").querySelector(`input[value="${language}"]`).checked = true;
  moneyFormat = new Intl.NumberFormat(locale, {style: "currency", currency: "ILS"});
  signedMoneyFormat = new Intl.NumberFormat(locale, {style: "currency", currency: "ILS", signDisplay: "exceptZero"});
  monthFormat = new Intl.DateTimeFormat(locale, {year: "numeric", month: "long", timeZone: "UTC"});
  monthNameFormat = new Intl.DateTimeFormat(locale, {month: "long", timeZone: "UTC"});
  chartMonthFormat = new Intl.DateTimeFormat(locale, {month: "short", timeZone: "UTC"});
  chartMoneyFormat = new Intl.NumberFormat(locale, {style: "currency", currency: "ILS", notation: "compact",
    minimumFractionDigits: 0, maximumFractionDigits: 1});
  shortMonthFormat = new Intl.DateTimeFormat(locale, {year: "numeric", month: "short", timeZone: "UTC"});
  countFormat = new Intl.NumberFormat(locale, {maximumFractionDigits: 3});
  document.querySelectorAll("[data-t]").forEach((node) => { node.textContent = t(node.dataset.t); });
  document.querySelectorAll("[data-aria]").forEach((node) => node.setAttribute("aria-label", t(node.dataset.aria)));
  renderScanModels();
}

const money = (cents) => `<bdi>${moneyFormat.format(cents / 100)}</bdi>`;
const cents = (value) => Math.round(Number(value) * 100);
function formatDate(iso) {
  const [year, month, day] = iso.split("-");
  return day ? `${day}/${month}/${year}` : "";
}

function parsePurchaseDate(value) {
  const match = /^(\d{2})\/(\d{2})\/(\d{4})$/.exec(value.trim());
  if (!match || match[3] === "0000") return "";
  const [, day, month, year] = match;
  const iso = `${year}-${month}-${day}`;
  const date = new Date(`${iso}T00:00:00Z`);
  return date.getUTCDate() === Number(day) && date.getUTCMonth() + 1 === Number(month) ? iso : "";
}

function showDate(iso) {
  return `<time datetime="${escapeHTML(iso)}" dir="ltr">${escapeHTML(formatDate(iso))}</time>`;
}
const showMonth = (iso) => monthFormat.format(new Date(`${iso}-01T00:00:00Z`));
const shortMonth = (iso) => shortMonthFormat.format(new Date(`${iso}-01T00:00:00Z`));
const safeCategory = (category) => [...categoryKeys, "discount", "adjustment"].includes(category) ? category : "other";
const bdi = (text) => `<bdi>${escapeHTML(text)}</bdi>`;
const barcodeText = (item) => item.barcode
  ? `<small class="item-barcode">${t("barcode")} · <bdi dir="ltr">${escapeHTML(item.barcode)}</bdi></small>` : "";
const quantityText = (item) => item.quantity_unit === "kg" ? `${bdi(item.quantity)} ${t("kgShort")}`
  : item.quantity_unit === "piece" ? `${bdi(item.quantity)} ${t("pieces")}` : `× ${bdi(item.quantity)}`;
const rateUnit = (item) => item.quantity_unit === "kg" ? t("perKg")
  : item.quantity_unit === "piece" ? t("perPiece") : t("unitPrice");

function printedRate(item) {
  return item.unit_price == null || item.unit_price === item.effective_rate
    ? "" : `<small>${t("printedRate")} · ${money(item.unit_price)} ${rateUnit(item)}</small>`;
}

function receiptItemCount(items) {
  const count = items.filter((item) => item.name.trim() || (item.amount != null && item.amount !== "")).length;
  return count === 1 ? t("oneItemLine") : t("itemLines").replace("{count}", countFormat.format(count));
}

async function api(path, init) {
  const response = await fetch(path, init);
  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    const error = new Error(body.error || "error");
    error.matches = body.matches;
    throw error;
  }
  if (response.status === 204) return;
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

function receiptRows(receipts, filtered = false) {
  if (!receipts.length) return filtered ? empty("noReceiptsInMonth", "noReceiptsInMonthHint", "receipt")
    : empty("noReceipts", "firstReceipt", "receipt");
  return `<div class="receipt-list">${receipts.map((r) => `<button class="receipt-row" data-receipt="${r.id}">
    <span class="metric-icon">${icon("receipt")}</span><span><b>${bdi(r.merchant)}</b><small>${showDate(r.purchased_on)}</small></span>
    <strong>${money(r.total)}</strong>${icon("right")}</button>`).join("")}</div>`;
}

function receiptHistory(receipts, selectedMonth) {
  if (selectedMonth || !receipts.length) return receiptRows(receipts, Boolean(selectedMonth));
  const groups = new Map();
  for (const receipt of receipts) {
    const period = receipt.purchased_on.slice(0, 7);
    if (!groups.has(period)) groups.set(period, []);
    groups.get(period).push(receipt);
  }
  return [...groups].map(([period, rows]) => `<section class="receipt-month-group">
    <h2>${showMonth(period)}</h2>${receiptRows(rows)}</section>`).join("");
}

function storeList(receipts, openStores) {
  if (!receipts.length) return empty("noSavedStores", "firstReceipt", "storefront");
  const stores = new Map();
  for (const {merchant_key: key, merchant} of receipts) {
    if (!stores.has(key)) stores.set(key, {key, merchant, count: 0});
    stores.get(key).count++;
  }
  const sorted = [...stores.values()].sort((a, b) => a.merchant.localeCompare(b.merchant, language));
  return sorted.map(({key, merchant, count}) => `<details class="store-history" data-store="${escapeHTML(key)}" ${openStores.has(key) ? "open" : ""}>
    <summary class="receipt-row"><span class="metric-icon">${icon("storefront")}</span>
      <span><b>${bdi(merchant)}</b><small>${tripCount(count)}</small></span>
      <span class="date-filter-chevron" aria-hidden="true"></span></summary>
    <div class="store-purchases"></div>
  </details>`).join("");
}

function storePurchase({id, purchased_on: date, purchase_time: time, total, items}) {
  return `<section class="store-purchase">
    <button type="button" class="receipt-row" data-receipt="${id}" aria-label="${escapeHTML(`${t("viewReceipt")} · ${formatDate(date)}${time ? ` · ${time}` : ""} · ${moneyFormat.format(total / 100)}`)}">
      <span class="metric-icon">${icon("receipt")}</span><span><b>${showDate(date)}</b>${time ? `<small>${bdi(time)}</small>` : ""}</span>
      <strong>${money(total)}</strong>${icon("right")}</button>
    ${savedReceiptItems(items)}
  </section>`;
}

async function loadStorePurchases(store) {
  const content = store.querySelector(".store-purchases");
  if (content.dataset.loaded || content.hasAttribute("aria-busy")) return;
  content.setAttribute("aria-busy", "true");
  content.innerHTML = `<p class="hint" role="status">${t("loadingStore")}</p>`;
  try {
    const query = new URLSearchParams({merchant: store.dataset.store});
    const purchases = await api(`/api/store-purchases?${query}`);
    if (!store.isConnected) return;
    content.innerHTML = purchases.length ? purchases.map(storePurchase).join("") : empty("noReceipts", null, "receipt");
    content.dataset.loaded = "true";
  } catch (error) {
    if (!store.isConnected) return;
    content.innerHTML = `<p class="error" role="alert"></p><button type="button" class="link-button" data-retry-store>${t("retry")}</button>`;
    message(content.querySelector(".error"), error.message);
  } finally {
    content.removeAttribute("aria-busy");
  }
}

function metric(label, value, help, glyph, tone) {
  return `<article class="card metric" data-tone="${tone}">
    <h2 class="metric-label"><span class="metric-icon">${icon(glyph)}</span>${t(label)}</h2>
    <div><strong>${value}</strong><small>${t(help)}</small></div>
  </article>`;
}

function categoryChart({categories, category_breakdown: breakdown, total}) {
  const rows = categories.filter(({category}) => categoryKeys.includes(category));
  const adjustments = categories.filter(({category}) => category === "discount" || category === "adjustment");
  const positive = rows.filter((row) => row.total > 0);
  const sum = positive.reduce((total, row) => total + row.total, 0);
  let cursor = 0;
  const segments = positive.map((row) => {
    const end = cursor + (row.total / sum) * 100;
    const segment = `${categoryColors[row.category]} ${cursor}% ${end}%`;
    cursor = end;
    return segment;
  }).join(",");
  return `<div class="chart-body">
    <div class="donut" ${segments ? `style="--segments:${segments}"` : ""}><span><b>${money(total)}</b></span></div>
    ${rows.length ? `<div class="chart-legend">${rows.map(({category, total}) =>
      `<details class="category-breakdown">
        <summary class="legend-line"><span class="dot" style="--dot:${categoryColors[category]}"></span>
          <span>${t(category)}</span><strong>${money(total)}</strong></summary>
        <ul>${(breakdown?.[category] ?? []).map((item) =>
          `<li>${item.category && legacyCategoryGroups.has(item.category) ? t(item.category) : bdi(item.category ?? item.name)}
            <span>${money(item.total)}</span></li>`).join("")}</ul>
      </details>`
    ).join("")}</div>` : `<div class="empty"><strong>${t("noCategories")}</strong><p>${t("noReport")}</p></div>`}
  </div>
  ${adjustments.length ? `<dl class="chart-adjustments">${adjustments.map(({category, total}) =>
    `<div><dt>${t(category)}</dt><dd>${signedMoney(total)}</dd></div>`).join("")}</dl>` : ""}`;
}

function storeBars(stores) {
  if (!stores.length) return empty("noStores", "noReport", "basket");
  const highest = Math.max(stores[0].total, 1);
  return `<div class="store-list">${stores.map((row) => `<div class="store-row">
    <div class="money-row"><span>${bdi(row.merchant)}</span><strong>${money(row.total)}</strong></div>
    <div class="bar" aria-hidden="true"><span style="width:${100 * row.total / highest}%"></span></div>
  </div>`).join("")}</div>`;
}

const signedMoney = (amount) => `<bdi>${signedMoneyFormat.format(amount / 100)}</bdi>`;
const budgetLabel = (category) => t(category === "overall" ? category : safeCategory(category));

function budgetAmountField(category, amount) {
  return `<span class="budget-amount-field">
    <input name="${category}" type="number" inputmode="decimal" min=".01" max="10000000" step=".01"
      ${category !== "overall" ? "required" : ""}
      ${category === "overall" && amount != null ? 'aria-describedby="budget-overall-help"' : ""}
      value="${amount == null ? "" : (amount / 100).toFixed(2)}">
    <span aria-hidden="true">₪</span>
  </span>`;
}

function budgetCategoryField(category, amount) {
  return `<div class="budget-edit-row" data-budget-category="${category}">
    <label><span>${budgetLabel(category)}</span>${budgetAmountField(category, amount)}</label>
    <button type="button" class="icon-button remove-item" data-remove-budget="${category}"
      aria-label="${t("removeBudgetCategory").replace("{category}", budgetLabel(category))}">
      <i class="trash-icon" aria-hidden="true"></i>
    </button>
  </div>`;
}

function availableBudgetCategories(active) {
  return `<option value="">${t("chooseBudgetCategory")}</option>${categoryKeys
    .filter((category) => !active.has(category))
    .map((category) => `<option value="${category}">${budgetLabel(category)}</option>`).join("")}`;
}

function budgetProgress(rows) {
  if (!rows.length) return `<p class="hint">${t("noBudgets")}</p>`;
  return `<div class="budget-list">${rows.map((row) => `<div class="budget-row" data-status="${row.status}">
    <div class="money-row"><strong>${budgetLabel(row.category)}</strong><span>${money(row.spent)} / ${money(row.amount)}</span></div>
    <progress value="${Math.min(row.spent, row.amount)}" max="${row.amount}" aria-label="${budgetLabel(row.category)}"></progress>
    <small>${t(row.status)} · ${countFormat.format(Math.round(100 * row.spent / row.amount))}%</small>
  </div>`).join("")}</div>`;
}

function budgetCard(rows) {
  return `<section id="budget-card" class="card report" data-tone="teal" aria-labelledby="budget-title">
    <div class="card-heading budget-heading">
      <h2 id="budget-title" class="report-title"><span class="metric-icon">${icon("calendar")}</span>${t("budgets")}</h2>
      <button type="button" id="edit-budget" class="button secondary" data-month="${month}"
        aria-haspopup="dialog" aria-controls="budget-dialog">${t(rows.length ? "editBudgets" : "setBudgets")}</button>
    </div>
    <div id="budget-progress">${budgetProgress(rows)}</div>
    <p id="budget-status" class="hint" role="status"></p>
  </section>`;
}

function openBudgetDialog(trigger) {
  const rows = trigger.budgets;
  const overall = rows.find((row) => row.category === "overall");
  const categories = rows.filter((row) => row.category !== "overall");
  const active = new Set(categories.map(({category}) => category));
  const form = $("budget-form");
  form.dataset.month = trigger.dataset.month;
  form.dataset.savedCategories = [...active].join(",");
  $("budget-dialog-title").textContent = trigger.textContent;
  $("budget-dialog-month").textContent = showMonth(form.dataset.month);
  $("save-budgets").textContent = t("saveBudgets");
  $("budget-fields").innerHTML = `
    <label class="budget-overall"><strong>${t("overallLimit")}</strong>${budgetAmountField("overall", overall?.amount)}</label>
    ${overall ? `<p class="hint" id="budget-overall-help">${t("budgetHelp")}</p>` : ""}
    <div class="budget-category-editor">
      <h3>${t("categoryLimits")}</h3>
      <p class="hint">${t("budgetCategoryHelp")}</p>
      <div id="budget-category-fields">${categories.map(({category, amount}) => budgetCategoryField(category, amount)).join("")}</div>
      <label id="budget-category-picker" ${active.size === categoryKeys.length ? "hidden" : ""}>
        <span>${t("addBudgetCategory")}</span>
        <select id="budget-category-select">${availableBudgetCategories(active)}</select>
      </label>
    </div>`;
  message($("budget-error"));
  budgetDialog.showModal();
  budgetDialog.querySelector(".budget-dialog-body").scrollTop = 0;
}

function comparisonTable(title, rows, compared) {
  if (!rows.length) return `<p class="comparison-empty">${t("noComparisonData")}</p>`;
  return `<div class="comparison-table"><table aria-label="${t(title)}">
    <thead><tr><th scope="col">${t(title)}</th><th scope="col">${shortMonth(month)}</th>
      <th scope="col">${shortMonth(compared)}</th><th scope="col">${t("change")}</th></tr></thead>
    <tbody>${rows.map((row) => `<tr><th scope="row">${row.label}</th><td>${money(row.current)}</td>
      <td>${money(row.previous)}</td><td>${signedMoney(row.change)}</td></tr>`).join("")}</tbody>
  </table></div>`;
}

function comparisonBreakdown(key, content) {
  return `<details name="spending-breakdown" data-comparison-detail="${key}" ${panelState.comparisonDetail === key ? "open" : ""}>
    <summary>${t(key)}<span class="date-filter-chevron" aria-hidden="true"></span></summary>
    ${content}
  </details>`;
}

function tripCount(count) {
  return count === 1 ? t("monthlyOneTrip") : t("monthlyTripCount").replace("{count}", countFormat.format(count));
}

function periodStats(trips, average) {
  return `<p class="comparison-meta"><span>${tripCount(trips)}</span>
    ${trips ? `<span>${t("compactAverage").replace("{amount}", money(average))}</span>` : ""}</p>`;
}

function trendScale(trend) {
  const half = Math.max(100, ...trend.map(({total}) => total)) / 2;
  const magnitude = 10 ** Math.floor(Math.log10(half));
  return 2 * magnitude * [1, 2, 5, 10].find((step) => step * magnitude >= half);
}

function trendLabel(point) {
  return point.trips
    ? `<strong>${showMonth(point.month)}</strong><span>${money(point.total)}</span><span>${tripCount(point.trips)}</span>`
    : `<strong>${showMonth(point.month)}</strong><span>${t("noSavedReceipts")}</span>`;
}

function spendingTrend(trend, range) {
  return `<section id="spending-trend" class="spending-trend" data-range="${range}" aria-labelledby="spending-trend-title">
    <div class="trend-heading">
      <h3 id="spending-trend-title">${t("monthlyTrend")}</h3>
      <select id="spending-trend-range" aria-label="${t("trendRange")}">
        ${Object.entries(trendRanges).map(([value, label]) => `<option value="${value}" ${range === value ? "selected" : ""}>${t(label)}</option>`).join("")}
      </select>
    </div>
    <p id="spending-trend-error" class="error" role="alert" hidden></p>
    <div id="spending-trend-content">${trendPlot(trend)}</div>
  </section>`;
}

function monthIndex(iso) {
  const [year, monthNumber] = iso.split("-").map(Number);
  return (year - 1) * 12 + monthNumber - 1;
}

function monthFromIndex(index) {
  return `${String(Math.floor(index / 12) + 1).padStart(4, "0")}-${String(index % 12 + 1).padStart(2, "0")}`;
}

function trendTimeline(trend) {
  const start = monthIndex(trend[0].month);
  const span = monthIndex(trend.at(-1).month) - start + 1;
  const selected = trend.find((point) => point.month === month)
    ?? (month >= trend[0].month && month <= trend.at(-1).month ? {month, trips: 0} : trend.at(-1));
  return {start, span, selected, position: (period) => (monthIndex(period) - start + .5) / span};
}

function trendTicks(trend, timeline) {
  const {start, span, selected, position} = timeline;
  const recorded = new Set(trend.filter(({trips}) => trips).map((point) => point.month));
  const interval = span <= 12 ? 1 : Math.ceil(span / 10);
  const picked = monthIndex(selected.month) - start;
  const indices = new Set([picked]);
  if (span - 1 - picked >= interval) indices.add(span - 1);
  for (let index = 0; index < span; index += interval) {
    if (interval === 1 || (Math.abs(index - picked) >= interval && span - 1 - index >= interval)) indices.add(index);
  }
  return [...indices].sort((a, b) => a - b).map((index) => {
    const period = monthFromIndex(start + index);
    const label = span > 12 ? shortMonth(period) : chartMonthFormat.format(new Date(`${period}-01T00:00:00Z`));
    return `<li style="--point-x:${position(period) * 100}%"
      aria-label="${escapeHTML(recorded.has(period) ? showMonth(period) : `${showMonth(period)} · ${t("noSavedReceipts")}`)}"
      ${index === picked ? 'class="trend-selected-month" aria-current="date"' : ""}><bdi>${label}</bdi></li>`;
  }).join("");
}

function trendPlot(trend) {
  if (!trend.some(({trips}) => trips)) return `<p class="hint">${t("noTrendReceipts")}</p>`;
  const timeline = trendTimeline(trend);
  const {span, selected, position} = timeline;
  const scale = trendScale(trend);
  return `<div class="trend-chart">
    <div class="trend-axis" aria-hidden="true">${[scale, scale / 2, 0].map((value) =>
      `<bdi>${chartMoneyFormat.format(value / 100)}</bdi>`).join("")}</div>
    <div class="trend-scroll" dir="ltr">
      <div class="trend-timeline" style="--trend-min-width:${span > 6 ? Math.min(span, 120) * 36 : 0}px">
        <div class="trend-plot">
          <canvas aria-hidden="true"></canvas>
          ${trend.map((point, index) => point.trips ? `<button type="button" class="trend-point" data-trend-point="${index}"
            aria-pressed="${point === selected}" aria-label="${escapeHTML(`${showMonth(point.month)} · ${moneyFormat.format(point.total / 100)} · ${tripCount(point.trips)}`)}"
            style="--point-x:${position(point.month) * 100}%;--point-y:${(1 - point.total / scale) * 100}%"></button>` : "").join("")}
        </div>
        <ol class="trend-months">${trendTicks(trend, timeline)}</ol>
      </div>
    </div>
  </div>
  <div class="trend-footer">
    <p class="trend-readout" aria-live="polite">${trendLabel(selected)}</p>
    <p class="hint trend-scroll-hint" hidden>${t("trendScroll")}</p>
  </div>`;
}

function mountSpendingTrend(trend) {
  const chart = $("spending-trend");
  const canvas = chart.querySelector("canvas");
  if (!canvas) return;
  const plot = canvas.parentElement;
  const {selected, position} = trendTimeline(trend);
  const scroll = chart.querySelector(".trend-scroll");
  const scrollHint = chart.querySelector(".trend-scroll-hint");
  const center = position(selected.month) * plot.clientWidth - scroll.clientWidth / 2;
  scroll.scrollLeft = Math.max(0, center);
  const scale = trendScale(trend);
  const context = canvas.getContext("2d");
  if (context) {
    const draw = () => {
      const {clientWidth: width, clientHeight: height} = plot;
      if (!width || !height) return;
      scrollHint.hidden = scroll.scrollWidth <= scroll.clientWidth;
      const ratio = Math.min(window.devicePixelRatio || 1, 8192 / width);
      canvas.width = Math.round(width * ratio);
      canvas.height = Math.round(height * ratio);
      context.setTransform(ratio, 0, 0, ratio, 0, 0);
      const style = getComputedStyle(chart);
      context.strokeStyle = style.getPropertyValue("--border").trim();
      context.lineWidth = 1;
      context.beginPath();
      for (const y of [.5, height / 2, height - .5]) {
        context.moveTo(0, y);
        context.lineTo(width, y);
      }
      context.stroke();
      context.strokeStyle = style.getPropertyValue("--trend-bar").trim();
      context.lineWidth = 2;
      context.lineJoin = "round";
      context.beginPath();
      let previousMonth = -2;
      for (const {month: period, trips, total} of trend) {
        if (!trips) continue;
        const ordinal = monthIndex(period);
        const x = width * position(period);
        const y = height * (1 - total / scale);
        if (ordinal === previousMonth + 1) context.lineTo(x, y);
        else context.moveTo(x, y);
        previousMonth = ordinal;
      }
      context.stroke();
    };
    draw();
    trendObserver = new ResizeObserver(draw);
    trendObserver.observe(plot);
    trendObserver.observe(scroll);
  }

  const readout = chart.querySelector(".trend-readout");
  const points = [...chart.querySelectorAll("[data-trend-point]")];
  let pinned = trend.indexOf(selected);
  let tabStop = pinned !== -1 ? pinned : Number(points.at(-1).dataset.trendPoint);
  let focused;
  let hovered;
  let displayed;
  const showPoint = () => {
    const current = hovered ?? focused ?? pinned;
    for (const point of points) {
      const index = Number(point.dataset.trendPoint);
      point.toggleAttribute("data-active", index === current);
      point.setAttribute("aria-pressed", String(index === pinned));
      point.tabIndex = index === tabStop ? 0 : -1;
    }
    if (current !== displayed) readout.innerHTML = trendLabel(trend[current] ?? selected);
    displayed = current;
  };
  for (const point of points) {
    const index = Number(point.dataset.trendPoint);
    point.addEventListener("pointerenter", (event) => {
      if (event.pointerType === "touch") return;
      hovered = index;
      showPoint();
    });
    point.addEventListener("pointerleave", () => {
      hovered = undefined;
      showPoint();
    });
    point.addEventListener("focus", () => { hovered = undefined; focused = tabStop = index; showPoint(); });
    point.addEventListener("blur", () => { focused = undefined; showPoint(); });
    point.addEventListener("click", () => { pinned = tabStop = index; showPoint(); });
    point.addEventListener("keydown", (event) => {
      if (!["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key)) return;
      event.preventDefault();
      if (event.key === "Home") points[0].focus();
      else if (event.key === "End") points.at(-1).focus();
      else {
        const step = event.key === "ArrowRight" ? 1 : -1;
        points[points.indexOf(point) + step]?.focus();
      }
    });
  }
  showPoint();
}

function comparisonSummary(comparison, total) {
  const {month: compared, previous_total: previousTotal, current_trips: currentTrips, previous_trips: previousTrips} = comparison;
  const currentAverage = currentTrips ? Math.round(total / currentTrips) : 0;
  const previousAverage = previousTrips ? Math.round(previousTotal / previousTrips) : 0;
  const tripDifference = currentTrips - previousTrips;
  const monthLabel = (iso) => {
    const parts = monthFormat.formatToParts(new Date(`${iso}-01T00:00:00Z`));
    const label = parts.find(({type}) => type === "month").value;
    const year = parts.find(({type}) => type === "year").value;
    return `<span class="comparison-month-date"><span>${label}</span><bdi>${year}</bdi></span>`;
  };
  return `<div class="comparison-summary">
      <div class="comparison-months">
        <div class="comparison-period comparison-month">
          <h3>${monthLabel(month)}</h3>
          <strong class="comparison-amount">${money(total)}</strong>
          ${periodStats(currentTrips, currentAverage)}
        </div>
        <div class="comparison-period comparison-month">
          <h3><button type="button" id="comparison-month-choice" data-month="${compared}"
            aria-haspopup="dialog" aria-controls="month-picker" aria-label="${t("compareWith")} · ${showMonth(compared)}">
            ${monthLabel(compared)}${icon("calendar")}
          </button></h3>
          <strong class="comparison-amount">${money(previousTotal)}</strong>
          ${periodStats(previousTrips, previousAverage)}
        </div>
      </div>
      <div class="comparison-period comparison-difference">
        <h3>${t("change")}</h3>
        <strong class="comparison-amount">${signedMoney(total - previousTotal)}</strong>
        <p class="comparison-meta"><span>${t("monthlyTripCount").replace("{count}", `<bdi>${tripDifference > 0 ? "+" : ""}${countFormat.format(tripDifference)}</bdi>`)}</span>
          ${currentTrips && previousTrips ? `<span>${t("compactAverage").replace("{amount}", signedMoney(currentAverage - previousAverage))}</span>` : ""}</p>
      </div>
    </div>`;
}

function comparisonBreakdowns(comparison) {
  const categories = comparison.categories.filter((row) => categoryKeys.includes(row.label))
    .map((row) => ({...row, label: t(row.label)}));
  const stores = comparison.stores.map((row) => ({...row, label: bdi(row.label)}));
  return `<div class="comparison-breakdowns">
    ${comparisonBreakdown("comparisonCategories", comparisonTable("category", categories, comparison.month))}
    ${comparisonBreakdown("comparisonStores", comparisonTable("store", stores, comparison.month))}
  </div>`;
}

function comparisonReport(data, range) {
  return `<section id="spending-comparison" class="card report" data-tone="blue" aria-labelledby="comparison-title">
    <h2 id="comparison-title" class="report-title"><span class="metric-icon">${icon("chart")}</span>${t("comparison")}</h2>
    <p id="comparison-error" class="error" role="alert" hidden></p>
    ${comparisonSummary(data.comparison, data.total)}
    ${spendingTrend(data.trend, range)}
    ${comparisonBreakdowns(data.comparison)}
  </section>`;
}

async function changeComparisonMonth(value) {
  const section = $("spending-comparison");
  const trigger = $("comparison-month-choice");
  if (!section || !trigger) return;
  // A second choice supersedes an earlier request, including a return to the displayed month.
  const ticket = Symbol();
  section.ticket = ticket;
  message($("comparison-error"));
  if (value === trigger.dataset.month) {
    section.removeAttribute("aria-busy");
    return;
  }
  section.setAttribute("aria-busy", "true");
  try {
    const query = new URLSearchParams({month, compare: value});
    const data = await api(`/api/journal?${query}`);
    if (!section.isConnected || section.ticket !== ticket) return;
    const focused = document.activeElement;
    comparisonMonth = value;
    section.querySelector(".comparison-summary").outerHTML = comparisonSummary(data.comparison, data.total);
    section.querySelector(".comparison-breakdowns").outerHTML = comparisonBreakdowns(data.comparison);
    const next = focused?.matches("[data-comparison-detail] > summary")
      ? $("spending-comparison").querySelector("details[open] > summary") : $("comparison-month-choice");
    if (focused === trigger || !focused?.isConnected) next?.focus({preventScroll: true});
  } catch (error) {
    if (section.isConnected && section.ticket === ticket) message($("comparison-error"), error.message);
  } finally {
    if (section.ticket === ticket) section.removeAttribute("aria-busy");
  }
}

async function changeSpendingRange(select) {
  const range = select.value;
  if (!Object.hasOwn(trendRanges, range)) return;
  const chart = $("spending-trend");
  const content = $("spending-trend-content");
  const ticket = Symbol();
  chart.ticket = ticket;
  panelState.trendRange = range;
  rememberPanelState();
  message($("spending-trend-error"));
  if (chart.dataset.range === range) {
    content.removeAttribute("aria-busy");
    return;
  }
  content.setAttribute("aria-busy", "true");
  try {
    const query = new URLSearchParams({month, range});
    const trend = await api(`/api/spending-trend?${query}`);
    if (!chart.isConnected || chart.ticket !== ticket) return;
    trendObserver?.disconnect();
    trendObserver = undefined;
    content.innerHTML = trendPlot(trend);
    chart.dataset.range = range;
    mountSpendingTrend(trend);
  } catch (error) {
    if (!chart.isConnected || chart.ticket !== ticket) return;
    select.value = panelState.trendRange = chart.dataset.range;
    rememberPanelState();
    message($("spending-trend-error"), error.message);
  } finally {
    if (chart.ticket === ticket) content.removeAttribute("aria-busy");
  }
}

function dashboard(data, range) {
  const count = data.receipts.length;
  return `<div class="dashboard">
    <div class="metrics">
      ${metric("spending", money(data.total), "tracked", "chart", "violet")}
      ${metric("logged", count, "thisMonth", "receipt", "rose")}
      ${metric("average", money(count ? Math.round(data.total / count) : 0), "perTrip", "basket", "teal")}
    </div>
    <div class="reports">
      <section class="card report"><h2 class="report-title"><span class="metric-icon">${icon("grid")}</span>${t("categories")}</h2>${categoryChart(data)}</section>
      <section class="card report" data-tone="amber"><h2 class="report-title"><span class="metric-icon">${icon("basket")}</span>${t("stores")}</h2>${storeBars(data.stores)}</section>
    </div>
    ${budgetCard(data.budgets)}
    ${comparisonReport(data, range)}
    <section id="price-alert-card" class="card report" data-tone="amber" aria-labelledby="price-alert-title" hidden></section>
    <section class="card recent" data-tone="rose"><div class="card-heading"><h2>${t("recent")}</h2><a class="link-button" href="#receipts" data-all-receipts>${t("viewAll")}</a></div>
      ${receiptRows(data.recent_receipts)}</section>
  </div>`;
}

function priceAlertRows(alerts) {
  return `<div class="receipt-list price-alert-list">${alerts.map((alert) => {
    const delta = alert.current_rate - alert.previous_rate;
    const percent = new Intl.NumberFormat(language === "he" ? "he-IL" : "en-IL",
      {style: "percent", signDisplay: "exceptZero", maximumFractionDigits: 1}).format(delta / alert.previous_rate);
    return `<button type="button" class="receipt-row" data-product="${alert.product_id}" data-name="${escapeHTML(alert.name)}">
      <span class="metric-icon">${icon("chart")}</span>
      <span><b>${bdi(alert.name)}</b><small>${bdi(alert.merchant)} · ${showDate(alert.previous_date)} ${money(alert.previous_rate)}
        · ${showDate(alert.purchased_on)} ${money(alert.current_rate)} ${rateUnit(alert)}</small></span>
      <strong>${bdi(percent)}</strong>${icon("right")}
    </button>`;
  }).join("")}</div>`;
}

async function loadPriceAlerts(expanded = false) {
  const card = $("price-alert-card");
  if (!card) return;
  try {
    const {alerts, unread} = await api("/api/price-alerts");
    if (!card.isConnected) return;
    card.hidden = !alerts.length;
    card.innerHTML = `<div class="card-heading alert-heading">
      <h2 id="price-alert-title" class="report-title"><span class="metric-icon">${icon("chart")}</span>${t("priceAlerts")}</h2>
      ${unread ? `<button type="button" class="link-button" id="read-price-alerts">${t("markPriceAlertsRead")} (${countFormat.format(unread)})</button>` : ""}
    </div>${priceAlertRows(expanded ? alerts : alerts.slice(0, 3))}
    ${alerts.length > 3 && !expanded ? `<button type="button" class="link-button" id="more-price-alerts">${t("showAllPriceAlerts")}</button>` : ""}
    <p id="price-alert-list-error" class="error" role="alert" hidden></p>`;
  } catch {
    if (card.isConnected) card.hidden = true;
  }
}

async function loadAlertSettings() {
  const form = $("price-alert-settings");
  form.inert = true;
  message($("price-alert-settings-status"));
  try {
    const {settings} = await api("/api/price-alerts");
    form.elements.increases.checked = settings.increases;
    form.elements.decreases.checked = settings.decreases;
    form.elements.threshold.value = settings.threshold;
    form.elements.min_purchases.value = settings.min_purchases;
  } catch (error) {
    message($("price-alert-settings-status"), error.message);
    return;
  }
  form.inert = false;
}

async function loadProducts() {
  const field = $("product-search");
  if (!field) return;
  searchRequest?.abort();
  const controller = new AbortController();
  searchRequest = controller;
  try {
    const query = new URLSearchParams({q: field.value, category: productCategory, compare: comparableProducts ? "1" : "0"});
    const list = await api(`/api/products?${query}`, {signal: controller.signal});
    if (field !== $("product-search") || searchRequest !== controller) return;
    message($("page-error"));
    $("product-list").innerHTML = list.length ? list.map((product) =>
      `<button class="receipt-row product-row" data-product="${product.id}" data-name="${escapeHTML(product.name)}">
        <span class="metric-icon">${icon("box")}</span><span><b>${bdi(product.name)}</b>
          <small>${t(safeCategory(product.category))}</small></span>
        <span class="product-counts"><strong>${comparisonStoreCount(product.store_count)}</strong>
          <small>${t(product.purchases === 1 ? "oneProductPurchase" : "productPurchaseCount")
            .replace("{count}", countFormat.format(product.purchases))}</small></span>${icon("right")}
      </button>`).join("") : empty(comparableProducts ? "noComparableProducts" : "noProducts", null, "box");
  } catch (error) {
    if (error.name !== "AbortError" && field === $("product-search")) message($("page-error"), error.message);
  }
}

async function loadLinkSuggestions() {
  const panel = $("product-link-suggestions");
  if (!panel) return;
  const ticket = panel.ticket = Symbol();
  try {
    const pairs = await api("/api/product-link-suggestions");
    if (!panel.isConnected || panel.ticket !== ticket) return;
    panel.hidden = !pairs.length;
    panel.innerHTML = pairs.length ? `<h3 id="product-link-suggestions-title">${t("suggestedProductLinks")}</h3>
      <ul>${pairs.map(([left, right]) => `<li>
        <strong>${bdi(left.name)} ↔ ${bdi(right.name)}</strong>
        <div class="suggestion-actions">
          <button type="button" class="button secondary" data-product="${left.id}" data-name="${escapeHTML(left.name)}"
            data-suggested-match="${right.id}">${t("reviewProductLink")}</button>
          <button type="button" class="link-button" data-dismiss-suggestion
            data-left-key="${escapeHTML(left.key)}" data-right-key="${escapeHTML(right.key)}">${t("dismissProductLink")}</button>
        </div>
      </li>`).join("")}</ul>` : "";
  } catch (error) {
    if (panel.isConnected && panel.ticket === ticket) message($("page-error"), error.message);
  }
}

async function dismissLinkSuggestion(button) {
  button.disabled = true;
  try {
    await api("/api/product-link-suggestions/dismiss", {
      method: "POST", headers: {...postHeaders, "Content-Type": "application/json"},
      body: JSON.stringify({keys: [button.dataset.leftKey, button.dataset.rightKey]}),
    });
    if (!button.isConnected) return;
    button.closest("li").remove();
    await loadLinkSuggestions();
    const next = $("product-link-suggestions")?.querySelector("[data-suggested-match]");
    (next ?? $("product-search"))?.focus();
  } catch (error) {
    if (button.isConnected) message($("page-error"), error.message);
  } finally {
    button.disabled = false;
  }
}

function shoppingRecommendation({items, stores, recommendation}) {
  const active = items.filter((item) => !item.checked);
  if (!active.length) return `<section class="card shopping-panel shopping-best" aria-labelledby="shopping-best-title">
    <div class="shopping-panel-title">${icon("basket")}<h2 id="shopping-best-title">${t("shoppingBasket")}</h2></div>
    <p class="shopping-note">${t(items.length ? "shoppingDone" : "shoppingEmpty")}</p>
  </section>`;
  const byId = new Map(active.map((item) => [item.id, item]));
  const byStore = new Map(stores.map((store) => [store.key, store.name]));
  const {total, missing, stops, one_stop, one_stop_total, savings} = recommendation;
  const storeNames = (keys) => keys.map((key) => bdi(byStore.get(key))).join(" · ");
  const title = total === null ? "shoppingBasket" : missing.length ? "shoppingPartial" : "shoppingCheapest";
  return `<section class="card shopping-panel shopping-best" aria-labelledby="shopping-best-title">
      <div class="shopping-panel-title">${icon("basket")}<h2 id="shopping-best-title">${t(title)}</h2></div>
      ${total === null ? `<p class="shopping-note">${t("shoppingNoEstimate")}</p>` : `<strong class="shopping-total">${money(total)}</strong>`}
      ${stops.map((stop) => `<section class="shopping-stop">
        <div class="shopping-heading"><h3>${bdi(byStore.get(stop.store))}</h3><strong>${money(stop.total)}</strong></div>
        <ul>${stop.items.map((line) => `<li>
          <div class="shopping-heading"><span>${bdi(byId.get(line.item_id).name)} · ${shoppingMeasure(byId.get(line.item_id))}</span>
            <span>${money(line.subtotal)}</span></div>
          ${line.tied_stores.length ? `<p class="hint">${t("shoppingSamePrice").replace("{stores}", storeNames(line.tied_stores))}</p>` : ""}
        </li>`).join("")}</ul>
      </section>`).join("")}
      ${missing.length ? `<div class="shopping-unpriced">
        <strong>${t("shoppingMissing")}</strong>
        <p>${missing.map((id) => bdi(byId.get(id).name)).join(" · ")}</p>
      </div>` : ""}
      ${one_stop.length && (savings > 0 || one_stop.length > 1) ? `<div class="shopping-stop">
        <div class="shopping-heading"><h3>${t("shoppingOneStop")}</h3><strong>${money(one_stop_total)}</strong></div>
        <p>${storeNames(one_stop)}</p>
        ${savings > 0 ? `<p class="shopping-savings">${t("shoppingSavings").replace("{amount}", money(savings))}</p>` : ""}
      </div>` : ""}
      ${total !== null && !one_stop.length && stores.length ? `<p class="shopping-note">${t("shoppingNoOneStop")}</p>` : ""}
      <p class="hint shopping-basis">${t("shoppingBasis")}</p>
    </section>
    <section class="card shopping-panel shopping-ranking" aria-labelledby="shopping-rank-title">
      <div class="shopping-panel-title">${icon("chart")}<h2 id="shopping-rank-title">${t("shoppingRank")}</h2></div>
      ${stores.length ? `<div class="shopping-stores">${stores.map((store) => `
        <details class="shopping-store">
          <summary>
            <span>${store.rank ? `<span class="shopping-rank">${countFormat.format(store.rank)}.</span> ` : ""}<strong>${bdi(store.name)}</strong>
              <small>${t("shoppingCoverage").replace("{covered}", countFormat.format(store.covered)).replace("{total}", countFormat.format(active.length))}</small>
            </span>
            <span class="shopping-store-price">${store.total === null ? `<small>${t("shoppingMissing")}</small>`
              : `<strong>${money(store.total)}</strong>${store.complete ? "" : `<small>${t("shoppingPartial")}</small>`}`}</span>
            <span class="shopping-chevron" aria-hidden="true"></span>
          </summary>
          <ul>${store.items.map((entry) => shoppingStoreItem(byId.get(entry.item_id), entry)).join("")}</ul>
        </details>`).join("")}</div>` : `<p class="shopping-note">${t("shoppingNoStores")}</p>`}
    </section>`;
}

function shoppingMeasure(item) {
  return `${bdi(countFormat.format(Number(item.quantity)))} ${t(item.unit === "kg" ? "kgShort" : "pieces")}`;
}

function priceMovement(change) {
  if (change == null) return "";
  if (!change) return `<small>${t("shoppingUnchanged")}</small>`;
  const decrease = change < 0;
  return `<small class="price-movement ${decrease ? "price-down" : "price-up"}">
    <span aria-hidden="true">${decrease ? "↓" : "↑"}</span>
    ${t(decrease ? "shoppingDecreased" : "shoppingIncreased")} ${money(Math.abs(change))}
  </small>`;
}

function shoppingStoreItem(item, {price, subtotal}) {
  return `<li class="shopping-store-item">
    <div class="shopping-heading"><strong>${bdi(item.name)} · ${shoppingMeasure(item)}</strong>
      ${subtotal === null ? "" : `<strong>${money(subtotal)}</strong>`}</div>
    ${price ? `<div class="shopping-evidence">
      <span>${t("shoppingLatest")} · ${money(price.latest.rate)} ${comparisonUnit(item.unit)} · ${showDate(price.latest.date)}</span>
      ${priceMovement(price.latest.change)}
      ${price.stale ? `<span class="shopping-gap">${t("shoppingStale")}</span>` : `<span>${t("shoppingEstimate")} · ${money(price.estimate)} ${comparisonUnit(item.unit)}</span>`}
      ${price.days === 1 ? `<span>${t("shoppingSingleDate")}</span>` : ""}
      <span>${t("shoppingRange")} · ${money(price.minimum)} – ${money(price.maximum)} ${comparisonUnit(item.unit)}</span>
      <details class="shopping-history"><summary>${t("shoppingPriceHistory")}</summary>
        <ul>${price.history.map((entry) => `<li><span>${showDate(entry.date)} · ${money(entry.rate)} ${comparisonUnit(item.unit)}</span>
          ${priceMovement(entry.change)}</li>`).join("")}</ul>
      </details>
    </div>` : `<p class="shopping-gap">${t(item.matched ? "shoppingMissing" : "shoppingNoMatch")}</p>`}
  </li>`;
}

async function mountShopping(container) {
  container.innerHTML = `<div class="shopping-page">
    <section class="card shopping-panel shopping-list" aria-labelledby="shopping-list-title">
      <header class="shopping-list-header">
        <div class="shopping-panel-title">${icon("receipt")}<h2 id="shopping-list-title">${t("shoppingItems")}</h2></div>
        <span id="shopping-progress" class="shopping-progress" role="status" hidden></span>
      </header>
      <form class="shopping-form" id="shopping-form">
        <label class="shopping-name">${t("shoppingProduct")}
          <input name="itemName" maxlength="160" dir="auto" autocomplete="off" required aria-controls="shopping-matches"></label>
        <div class="shopping-matches" id="shopping-matches" hidden></div>
        <p id="shopping-match-status" class="hint" role="status" hidden></p>
        <label>${t("shoppingQuantity")}<input name="quantity" type="number" dir="ltr" min="1" max="100000" step="1" value="1" required></label>
        <label>${t("shoppingUnit")}<select name="unit"><option value="piece">${t("pieces")}</option>
          <option value="kg">${t("shoppingKg")}</option></select></label>
        <div class="shopping-actions"><button class="button primary" type="submit">${icon("plus")}<span>${t("shoppingAdd")}</span></button>
          <button class="button secondary" id="shopping-cancel" type="button" hidden>${t("cancel")}</button></div>
      </form>
      <p id="shopping-error" class="error" role="alert" hidden></p>
      <ul id="shopping-items" class="shopping-items"></ul>
    </section>
    <div id="shopping-results"><p class="hint" role="status">${t("shoppingLoading")}</p></div>
  </div>`;
  const form = $("shopping-form");
  const {itemName, quantity, unit} = form.elements;
  const matches = $("shopping-matches");
  const list = $("shopping-items");
  const progress = $("shopping-progress");
  const results = $("shopping-results");
  const error = $("shopping-error");
  const cancel = $("shopping-cancel");
  const submitLabel = form.querySelector("[type=submit] span");
  let items = [];
  let productId = null;
  let editId;
  let search;
  let searchTimer;
  let busy = false;

  function updateUnit() {
    quantity.step = quantity.min = unit.value === "kg" ? ".001" : "1";
  }

  function clearMatches() {
    clearTimeout(searchTimer);
    search?.abort();
    matches.replaceChildren();
    matches.hidden = true;
  }

  function resetForm() {
    editId = undefined;
    productId = null;
    form.reset();
    updateUnit();
    clearMatches();
    message($("shopping-match-status"));
    submitLabel.textContent = t("shoppingAdd");
    cancel.hidden = true;
  }

  async function refresh() {
    const data = await api("/api/shopping-list");
    if (!form.isConnected) return;
    items = data.items;
    progress.textContent = items.length ? t("shoppingProgress")
      .replace("{checked}", countFormat.format(items.filter((item) => item.checked).length))
      .replace("{total}", countFormat.format(items.length)) : "";
    progress.hidden = !items.length;
    list.innerHTML = items.map((item) => `<li data-shopping-id="${item.id}">
      <label><input type="checkbox" ${item.checked ? "checked" : ""}>
        <span class="shopping-item-name"><strong>${bdi(item.name)}</strong><small>${shoppingMeasure(item)}</small></span></label>
      <div class="shopping-actions">
        <button type="button" class="link-button" data-shopping-edit>${t("shoppingEdit")}</button>
        <button type="button" class="link-button shopping-remove" data-shopping-remove>${t("shoppingRemove")}</button>
      </div>
    </li>`).join("");
    results.innerHTML = shoppingRecommendation(data);
  }

  async function mutate(action, after) {
    if (busy) return false;
    busy = true;
    list.inert = form.inert = true;
    message(error);
    try {
      await action();
      if (form.isConnected) after?.();
      await refresh();
      return true;
    } catch (failure) {
      if (form.isConnected) message(error, failure.message);
      return false;
    } finally {
      busy = false;
      list.inert = form.inert = false;
    }
  }

  itemName.addEventListener("input", () => {
    productId = null;
    message($("shopping-match-status"));
    clearMatches();
    const query = itemName.value.trim();
    if (!query) return;
    searchTimer = setTimeout(async () => {
      const controller = search = new AbortController();
      try {
        const products = await api(`/api/products?${new URLSearchParams({q: query})}`, {signal: controller.signal});
        if (!form.isConnected || controller.signal.aborted) return;
        matches.hidden = !products.length;
        matches.innerHTML = products.slice(0, 8).map((product) => `<button type="button" class="product-link-option"
          data-match-id="${product.id}" data-match-name="${escapeHTML(product.name)}">
          <strong>${bdi(product.name)}</strong><small>${t(safeCategory(product.category))}
          ${product.barcode ? `· ${bdi(product.barcode)}` : ""}</small></button>`).join("");
      } catch (failure) {
        if (form.isConnected && !controller.signal.aborted) message(error, failure.message);
      }
    }, 180);
  });
  matches.addEventListener("click", (event) => {
    const match = event.target.closest("[data-match-id]");
    if (!match) return;
    productId = Number(match.dataset.matchId);
    itemName.value = match.dataset.matchName;
    clearMatches();
    message($("shopping-match-status"), "shoppingMatched");
    quantity.focus();
  });
  unit.addEventListener("change", updateUnit);
  cancel.addEventListener("click", () => { resetForm(); itemName.focus(); });
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    clearMatches();
    const id = editId;
    const data = {name: itemName.value, product_id: productId, quantity: quantity.value, unit: unit.value};
    void mutate(() => api(id ? `/api/shopping-list/items/${id}` : "/api/shopping-list/items", {
      method: id ? "PUT" : "POST", headers: {...postHeaders, "Content-Type": "application/json"},
      body: JSON.stringify(data),
    }), resetForm).then((saved) => { if (saved && form.isConnected) itemName.focus(); });
  });
  list.addEventListener("change", async (event) => {
    const checkbox = event.target;
    if (checkbox.type !== "checkbox") return;
    const id = checkbox.closest("[data-shopping-id]").dataset.shoppingId;
    const saved = await mutate(() => api(`/api/shopping-list/items/${id}`, {
      method: "PUT", headers: {...postHeaders, "Content-Type": "application/json"},
      body: JSON.stringify({checked: checkbox.checked}),
    }));
    if (saved) list.querySelector(`[data-shopping-id="${id}"] input`)?.focus();
    else checkbox.checked = !checkbox.checked;
  });
  list.addEventListener("click", async (event) => {
    const button = event.target.closest("button");
    if (!button) return;
    const id = Number(button.closest("[data-shopping-id]").dataset.shoppingId);
    if (button.hasAttribute("data-shopping-remove")) {
      const saved = await mutate(() => api(`/api/shopping-list/items/${id}`, {method: "DELETE", headers: postHeaders}),
        () => { if (editId === id) resetForm(); });
      if (saved && form.isConnected) itemName.focus();
      return;
    }
    const item = items.find((entry) => entry.id === id);
    resetForm();
    editId = id;
    productId = item.product_id;
    itemName.value = item.name;
    quantity.value = item.quantity;
    unit.value = item.unit;
    updateUnit();
    if (item.matched) message($("shopping-match-status"), "shoppingMatched");
    submitLabel.textContent = t("shoppingSave");
    cancel.hidden = false;
    itemName.focus();
  });
  try {
    await refresh();
  } catch (failure) {
    if (form.isConnected) {
      results.replaceChildren();
      message(error, failure.message);
    }
  }
}

async function render() {
  const ticket = ++viewCounter;
  const route = location.hash.slice(1);
  const page = ["receipts", "stores", "products", "shopping", "settings"].includes(route) ? route : "overview";
  $("page-title").textContent = t(page === "stores" ? "storesNav" : page);
  $("month-toolbar").hidden = !["overview", "receipts"].includes(page);
  $("receipt-date-filter").hidden = page !== "receipts";
  $("month-control").hidden = page !== "overview";
  $("settings").hidden = page !== "settings";
  $("month-label").textContent = showMonth(month);
  if (page === "receipts") {
    const isCurrent = receiptMonth === localDate().slice(0, 7);
    const customMonth = receiptMonth && !isCurrent ? showMonth(receiptMonth) : "";
    $("receipt-all-dates").setAttribute("aria-pressed", String(!receiptMonth));
    $("receipt-current-month").setAttribute("aria-pressed", String(isCurrent));
    $("receipt-month-choice").setAttribute("aria-pressed", String(Boolean(customMonth)));
    $("receipt-month-choice").setAttribute("aria-label", customMonth ? `${t("chooseMonth")} · ${customMonth}` : t("chooseMonth"));
    $("receipt-month-label").textContent = customMonth || t("chooseMonth");
  }
  document.querySelectorAll("[data-nav]").forEach((node) => {
    if (node.dataset.nav === page) node.setAttribute("aria-current", "page");
    else node.removeAttribute("aria-current");
  });
  message($("page-error"));
  trendObserver?.disconnect();
  trendObserver = undefined;
  const openStores = new Set([...$("view").querySelectorAll(".store-history[open]")].map((store) => store.dataset.store));
  $("view").replaceChildren();
  if (page === "settings") {
    void loadAlertSettings();
    return;
  }
  if (page === "shopping") {
    await mountShopping($("view"));
    return;
  }
  if (page === "products") {
    $("view").innerHTML = `<section class="card product-card" data-tone="teal"><h2>${t("history")}</h2><p class="hint">${t("productHint")}</p>
      <div class="product-filters">
        <input type="search" id="product-search" aria-label="${t("search")}" placeholder="${t("search")}" dir="auto">
        <select id="product-category" aria-label="${t("category")}">
          <option value="">${t("allCategories")}</option>
          ${categoryKeys.map((key) => `<option value="${key}">${t(key)}</option>`).join("")}
        </select>
      </div>
      <button type="button" class="button secondary compare-product-filter" id="compare-products" aria-pressed="${comparableProducts}">
        ${icon("basket")}${t("compareProducts")}</button>
      <section class="product-link-suggestions" id="product-link-suggestions" aria-labelledby="product-link-suggestions-title" hidden></section>
      <div id="product-list" class="receipt-list"></div></section>`;
    $("product-search").addEventListener("input", loadProducts);
    const categoryFilter = $("product-category");
    categoryFilter.value = productCategory;
    categoryFilter.addEventListener("change", () => {
      productCategory = categoryFilter.value;
      loadProducts();
    });
    $("compare-products").addEventListener("click", (event) => {
      comparableProducts = !comparableProducts;
      event.currentTarget.setAttribute("aria-pressed", String(comparableProducts));
      loadProducts();
    });
    await Promise.all([loadProducts(), loadLinkSuggestions()]);
    return;
  }
  try {
    if (page === "receipts") {
      const selectedMonth = receiptMonth;
      const filter = selectedMonth ? `?month=${encodeURIComponent(selectedMonth)}` : "";
      const receipts = await api(`/api/receipts${filter}`);
      if (ticket !== viewCounter) return;
      $("view").innerHTML = `<div class="card recent" data-tone="rose">${receiptHistory(receipts, selectedMonth)}</div>`;
    } else if (page === "stores") {
      const receipts = await api("/api/receipts");
      if (ticket !== viewCounter) return;
      $("view").innerHTML = `<div class="card recent stores-card" data-tone="amber">${storeList(receipts, openStores)}</div>`;
      $("view").querySelectorAll(".store-history[open]").forEach(loadStorePurchases);
    } else {
      const range = panelState.trendRange;
      const query = new URLSearchParams({month, compare: comparisonMonth ?? shiftedMonth(-1) ?? month, range});
      const data = await api(`/api/journal?${query}`);
      if (ticket !== viewCounter) return;
      $("view").innerHTML = dashboard(data, range);
      $("edit-budget").budgets = data.budgets;
      mountSpendingTrend(data.trend);
      void loadPriceAlerts();
    }
  } catch (error) {
    if (ticket === viewCounter) message($("page-error"), error.message);
  }
}

function shiftedMonth(delta) {
  const shifted = new Date(`${month}-01T00:00:00Z`);
  shifted.setUTCMonth(shifted.getUTCMonth() + delta);
  if (shifted.getUTCFullYear() >= 1 && shifted.getUTCFullYear() <= 9999) {
    return shifted.toISOString().slice(0, 7);
  }
}

function shiftMonth(delta) {
  const shifted = shiftedMonth(delta);
  if (shifted) {
    month = shifted;
    render();
  }
}

function pickerMonth(number) {
  return `${String(pickerYear).padStart(4, "0")}-${String(number).padStart(2, "0")}`;
}

function selectedPickerMonth() {
  if (monthPickerTrigger?.id === "comparison-month-choice") return monthPickerTrigger.dataset.month;
  return monthPickerTrigger?.id === "receipt-month-choice" ? receiptMonth : month;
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
    button.setAttribute("aria-pressed", String(value === selectedPickerMonth()));
    if (value === now) button.setAttribute("aria-current", "date");
    else button.removeAttribute("aria-current");
  }
}

function openMonthPicker(trigger) {
  monthPickerTrigger = trigger;
  $("month-options").innerHTML = Array.from({length: 12}, (_, index) => {
    const name = monthNameFormat.format(new Date(Date.UTC(2024, index, 1)));
    return `<button type="button" class="button month-option" data-month="${index + 1}">${escapeHTML(name)}</button>`;
  }).join("");
  const initial = selectedPickerMonth() ?? localDate().slice(0, 7);
  updatePickerYear(Number(initial.slice(0, 4)));
  monthPicker.showModal();
  const options = $("month-options");
  (options.querySelector('[aria-pressed="true"]') ?? options.querySelector('[aria-current="date"]')
    ?? options.firstElementChild).focus();
}

function selectMonth(value) {
  monthPicker.close();
  if (monthPickerTrigger?.id === "comparison-month-choice") {
    void changeComparisonMonth(value);
  } else if (monthPickerTrigger?.id === "receipt-month-choice") {
    selectReceiptMonth(value);
  } else if (value !== month) {
    month = value;
    render();
  }
}

function selectReceiptMonth(value) {
  if (value === receiptMonth) return;
  receiptMonth = value;
  render();
}

function resetEditor() {
  $("details").ticket = undefined;
  $("details").receipt = undefined;
  $("details").productId = undefined;
  $("details").productReport = undefined;
  delete editor.dataset.savedReceipt;
  delete editor.dataset.editReceipt;
  delete editor.dataset.productPrices;
  $("save-label").dataset.t = "save";
  $("save-label").textContent = t("save");
  requestId = undefined;
  importFingerprint = undefined;
  clearImportConfirmation();
  reviewNotice = undefined;
  reviewSaveAttempted = false;
  $("review").querySelectorAll("[aria-invalid]").forEach((field) => showReceiptFieldError(field));
  message($("review-items-error"));
  scanRequest?.abort();
  scanRequest = undefined;
  delete editor.dataset.scanning;
  photoViewer.close();
  $("full-photo").removeAttribute("src");
  photoAttachment = undefined;
  hasSavedPhoto = false;
  showReceiptPhoto();
  $("review").before($("photo-stage"));
  $("capture-options").hidden = true;
  $("review").hidden = true;
  $("details").hidden = true;
  $("details").replaceChildren();
  $("camera").value = "";
  $("upload").value = "";
  $("import-file").value = "";
  $("email-import").reset();
  $("email-import-panel").open = false;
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
  const byPiece = !byWeight && !(editor.dataset.editReceipt && item.quantity_unit === null);
  const legacyCategory = legacyCategoryGroups.has(item.category) ? item.category : "";
  const category = legacyCategory ? legacyCategoryGroups.get(legacyCategory) : item.category;
  const option = (key) => `<option value="${key}" ${key === category ? "selected" : ""}>${t(key)}</option>`;
  row.innerHTML = `<div>
      <label class="item-name"><span>${t("name")}</span><span class="item-name-control">
        <textarea data-field="name" rows="1" maxlength="160" required dir="auto"></textarea>
      </span></label>
      <label class="editable-barcode"><span>${t("barcode")}</span><input data-field="barcode" type="text"
        dir="ltr" autocomplete="off" maxlength="32" pattern="[A-Za-z0-9][A-Za-z0-9\\-]{0,31}"
        value="${escapeHTML(item.barcode)}"></label>
    </div>
    <div class="item-measure">
      <div class="item-unit">
        <span id="${unitGroup}-label">${t("quantityUnit")}</span>
        <div class="settings-toggle" role="radiogroup" aria-labelledby="${unitGroup}-label">
          <label><input type="radio" name="${unitGroup}" data-field="quantity_unit" value="piece" aria-label="${t("pieces")}" ${byPiece ? "checked" : ""}><span aria-hidden="true">${t("pieceShort")}</span></label>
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
  const categorySelect = row.querySelector('[data-field="category"]');
  if (legacyCategory) {
    // Preserve the original retry payload until the user changes this field.
    categorySelect.dataset.legacyCategory = legacyCategory;
    categorySelect.addEventListener("change", () => delete categorySelect.dataset.legacyCategory);
  }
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
    const byWeight = row.querySelector('[data-field="quantity_unit"]:checked')?.value === "kg";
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
  if (draft.receiptId) editor.dataset.editReceipt = draft.receiptId;
  const editing = Boolean(draft.receiptId);
  requestId = draft.requestId ?? Array.from(crypto.getRandomValues(new Uint8Array(16)),
    (byte) => byte.toString(16).padStart(2, "0")).join("");
  reviewNotice = notice;
  importFingerprint = draft.importFingerprint;
  $("capture-options").hidden = true;
  $("review-photo").append($("photo-stage"));
  hasSavedPhoto = Boolean(draft.receiptId && draft.hasPhoto);
  if (hasSavedPhoto && !photoAttachment) showReceiptPhoto(receiptPhotoURL(draft.receiptId));
  $("review").hidden = false;
  $("editor-title").textContent = t(editing ? "editReceipt" : "review");
  $("save-label").dataset.t = editing ? "saveChanges" : "save";
  $("save-label").textContent = t($("save-label").dataset.t);
  $("merchant").value = draft.merchant ?? "";
  $("date").value = draft.dateInput ?? formatDate(draft.date ?? localDate());
  $("total").value = draft.total ?? "";
  $("discount").value = draft.discount ?? 0;
  fillReceiptMetadata(draft.metadata ?? {});
  for (const item of (restoring || draft.items?.length ? draft.items : [undefined]).slice(0, 300)) {
    addItem(editing && item ? {...item, quantity_unit: item.quantity_unit ?? null} : item);
  }
  message($("scan-status"));
  message($("review-status"), reviewNotice);
  validateTotal();
  if (Array.isArray(draft.duplicateMatches) && draft.duplicateMatches.length) {
    showImportConfirmation(draft.duplicateMatches);
    $("import-duplicate").focus();
  }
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
    merchant: $("merchant").value, date: parsePurchaseDate($("date").value),
    total: $("total").value, discount: $("discount").value || "0",
    requestId, metadata, importFingerprint,
    items: [...$("items").children].map((row) => Object.fromEntries(
      [...row.querySelectorAll("[data-field]:not([type=radio]), [data-field]:checked")]
        .map((input) => [input.dataset.field, input.dataset.legacyCategory || input.value || (input.dataset.field === "discount" ? "0" : "")])
    ))
  };
}

function rememberDraft() {
  const draft = collect();
  if (importConfirmation && importConfirmation.draft !== JSON.stringify(draft)) clearImportConfirmation();
  try {
    const receiptId = Number(editor.dataset.editReceipt) || undefined;
    sessionStorage.setItem(draftKey, JSON.stringify({
      ...draft, dateInput: $("date").value, receiptId, hasPhoto: hasSavedPhoto, reviewNotice,
      duplicateMatches: importConfirmation?.matches,
    }));
  } catch {}
}

const receiptPhotoURL = (id) => `/api/receipts/${id}/photo`;

function showReceiptPhoto(src) {
  if (photoURL?.startsWith("blob:")) URL.revokeObjectURL(photoURL);
  photoURL = src;
  $("photo-stage").hidden = true;
  const preview = $("photo-preview");
  if (src) preview.src = src;
  else preview.removeAttribute("src");
  const label = $("attach-photo-label");
  label.dataset.t = photoAttachment || hasSavedPhoto ? "replacePhoto" : "attachPhoto";
  label.textContent = t(label.dataset.t);
}

function attachReceiptPhoto(file) {
  photoAttachment = file;
  try { sessionStorage.removeItem(previewKey); } catch {}
  showReceiptPhoto(URL.createObjectURL(file));
}

function receiptPhotoBlob(encoded) {
  const bytes = Uint8Array.from(atob(encoded), (character) => character.charCodeAt(0));
  return new Blob([bytes], {type: "image/jpeg"});
}

function rememberPreview() {
  const photo = $("photo-preview");
  if (!photoAttachment || $("review").hidden || !photo.naturalWidth) return;
  try {
    if (sessionStorage.getItem(previewKey)) return;
    const scale = Math.min(1, 3200 / Math.max(photo.naturalWidth, photo.naturalHeight));
    const canvas = document.createElement("canvas");
    canvas.width = Math.max(1, Math.round(photo.naturalWidth * scale));
    canvas.height = Math.max(1, Math.round(photo.naturalHeight * scale));
    const context = canvas.getContext("2d", {alpha: false});
    context.fillStyle = "#fff";
    context.fillRect(0, 0, canvas.width, canvas.height);
    context.drawImage(photo, 0, 0, canvas.width, canvas.height);
    sessionStorage.setItem(previewKey, canvas.toDataURL("image/jpeg", .90).split(",")[1]);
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
      || (draft.receiptId !== undefined && (!Number.isSafeInteger(draft.receiptId) || draft.receiptId <= 0))
      || draft.items.some((item) => !item || typeof item !== "object")) return;
  openEditor(t("review"));
  const notices = ["partialScan", "unverifiedItems", "verificationUnavailable"];
  openReview(draft, notices.includes(draft.reviewNotice) ? draft.reviewNotice : "", true);
  try {
    const preview = sessionStorage.getItem(previewKey);
    if (preview) {
      photoAttachment = receiptPhotoBlob(preview);
      showReceiptPhoto(URL.createObjectURL(photoAttachment));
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
}

function receiptFieldError(field) {
  if (field.required && !field.value.trim() && !field.validity.badInput) return "requiredField";
  if (field.id === "date") return parsePurchaseDate(field.value) ? "" : "invalid_date";
  if (field.validity.valid) return "";
  if (field.dataset.field === "quantity") return "invalid_quantity";
  if (field.dataset.field === "barcode") return "invalid_barcode";
  if (field.dataset.receiptField === "purchase_time") return "invalid_purchase_time";
  if (field.type === "number") return "invalid_money";
  return "error";
}

function showReceiptFieldError(field, key) {
  const label = field.closest("label");
  let note = label.querySelector(".field-error");
  if (!key) {
    if (note) {
      field.removeAttribute("aria-invalid");
      field.removeAttribute("aria-describedby");
      note.remove();
    }
    return;
  }
  if (!note) {
    const caption = label.firstElementChild;
    caption.id ||= `receipt-field-label-${nextFieldError++}`;
    note = document.createElement("small");
    note.className = "field-error";
    note.id = `${caption.id}-error`;
    label.append(note);
    field.setAttribute("aria-labelledby", caption.id);
    field.setAttribute("aria-describedby", note.id);
    field.setAttribute("aria-invalid", "true");
  }
  if (note.textContent !== t(key)) note.textContent = t(key);
}

function validateReceiptFields(focusFirst = false) {
  let firstInvalid;
  for (const field of $("review").querySelectorAll("input, textarea")) {
    if (!field.willValidate || field.type === "radio") continue;
    const key = receiptFieldError(field);
    if (key || field.hasAttribute("aria-invalid")) showReceiptFieldError(field, key);
    if (key) {
      firstInvalid ??= field;
      const details = field.closest("details");
      if (details && focusFirst) details.open = true;
    }
  }
  const noItems = !$("items").children.length;
  message($("review-items-error"), noItems ? "requiredItem" : "");
  if (noItems && (!firstInvalid || firstInvalid.closest(".receipt-finances"))) firstInvalid = $("add-item");
  if (focusFirst && firstInvalid) {
    firstInvalid.focus({preventScroll: true});
    firstInvalid.scrollIntoView({block: "center"});
  }
  return !firstInvalid;
}

function refreshReceiptReview() {
  validateTotal();
  if (reviewSaveAttempted) validateReceiptFields();
  rememberDraft();
}

async function scanReceipt({file, emailText, importing = false}) {
  if (!file && !emailText) return;
  resetEditor();
  if (file && file.size > 15.9 * 1024 * 1024) {
    $("capture-options").hidden = false;
    message($("editor-error"), "image_size");
    return;
  }
  if (!importing) attachReceiptPhoto(file);
  editor.dataset.scanning = "";
  message($("scan-status"), importing ? "importingReceipt" : "scanning");
  const controller = new AbortController();
  scanRequest = controller;
  const body = new FormData();
  if (file) body.append("receipt", file);
  else body.append("email_text", emailText);
  if (scanModel) body.append("model", scanModel);
  try {
    const draft = await api(importing ? "/api/import-receipt" : "/api/scan", {
      method: "POST", headers: postHeaders, body, signal: controller.signal,
    });
    if (scanRequest !== controller || !editor.open) return;
    let notice = draft.scan_partial ? "partialScan" : "";
    if (draft.unverified_items) notice = "unverifiedItems";
    if (draft.verification_unavailable) notice = "verificationUnavailable";
    if (draft.photoPreview) attachReceiptPhoto(receiptPhotoBlob(draft.photoPreview));
    openReview(draft, notice);
  } catch (error) {
    if (controller.signal.aborted || !editor.open) return;
    message($("scan-status"));
    $("capture-options").hidden = false;
    if (emailText) {
      $("email-import-panel").open = true;
      $("email-body").value = emailText;
    }
    message($("editor-error"), error.message);
  } finally {
    if (scanRequest === controller) {
      scanRequest = undefined;
      delete editor.dataset.scanning;
    }
  }
}

function showReceiptNotice(key) {
  const notice = $("receipt-notice");
  const ticket = Symbol();
  notice.ticket = ticket;
  delete notice.dataset.status;
  notice.textContent = t(key);
  clearTimeout(receiptNoticeTimer);
  receiptNoticeTimer = setTimeout(() => { notice.textContent = ""; }, 4000);
  return ticket;
}

async function showSaveNotice(receiptMonth, receiptId) {
  const ticket = showReceiptNotice("savedReceipt");
  const notice = $("receipt-notice");
  const [budgets, prices] = await Promise.allSettled([
    api(`/api/budgets?month=${encodeURIComponent(receiptMonth)}`), api("/api/price-alerts"),
  ]);
  const alerts = (budgets.value ?? []).filter(({status}) => status !== "on_track");
  const newPrices = prices.value?.alerts.some((alert) => alert.receipt_id === receiptId);
  if (notice.ticket !== ticket || (!alerts.length && !newPrices)) return;
  if (alerts.length) notice.dataset.status = alerts.some(({status}) => status === "exceeded") ? "exceeded" : "approaching";
  notice.textContent = [t("savedReceipt"), ...alerts.map(({category, status}) => `${budgetLabel(category)} · ${t(status)}`),
    ...(newPrices ? [t("newPriceAlerts")] : [])].join("\n");
  clearTimeout(receiptNoticeTimer);
  receiptNoticeTimer = setTimeout(() => { notice.textContent = ""; }, 7500);
}

function clearImportConfirmation() {
  importConfirmation = undefined;
  $("import-duplicate").hidden = true;
  $("import-matches").replaceChildren();
}

function showImportConfirmation(matches) {
  importConfirmation = {draft: JSON.stringify(collect()), ids: matches.map(({id}) => id), matches};
  $("import-matches").innerHTML = matches.map((match) =>
    `<li>${bdi(match.merchant)} · ${showDate(match.purchased_on)} · ${money(match.total)}</li>`).join("");
  $("import-duplicate").hidden = false;
}

async function submit(event, acceptImport = false) {
  event.preventDefault();
  if (saving) return;
  reviewSaveAttempted = true;
  message($("editor-error"));
  if (!validateReceiptFields(true)) return;
  const draft = collect();
  const receiptId = editor.dataset.editReceipt;
  if (acceptImport) {
    if (importConfirmation?.draft !== JSON.stringify(draft)) return;
    draft.confirmedImportMatches = importConfirmation.ids;
  }
  saving = true;
  $("save").disabled = true;
  $("save").dataset.saving = "";
  $("save-label").textContent = t("savingReceipt");
  $("close").disabled = true;
  $("review").inert = true;
  try {
    const path = receiptId ? `/api/receipts/${receiptId}` : "/api/receipts";
    const json = JSON.stringify(draft);
    let body = json;
    const headers = {...postHeaders};
    if (photoAttachment) {
      body = new FormData();
      body.append("draft", new Blob([json], {type: "application/json"}), "receipt.json");
      body.append("photo", photoAttachment);
    } else {
      headers["Content-Type"] = "application/json";
    }
    const saved = await api(path, {
      method: receiptId ? "PUT" : "POST",
      headers, body,
    });
    dismissEditor();
    const savedMonth = draft.date.slice(0, 7);
    if (["#receipts", "#products"].includes(location.hash) && savedMonth !== receiptMonth) receiptMonth = null;
    if (receiptId) showReceiptNotice("updatedReceipt");
    else void showSaveNotice(savedMonth, saved.id);
    if (location.hash === "#products") location.hash = "#receipts";
    else render();
  } catch (error) {
    if (error.message === "duplicate_import" && error.matches?.length) {
      showImportConfirmation(error.matches);
      rememberDraft();
    } else {
      message($("editor-error"), error.message);
      $("editor-error").scrollIntoView({block: "nearest"});
    }
  } finally {
    saving = false;
    $("save").disabled = false;
    delete $("save").dataset.saving;
    $("save-label").textContent = t($("save-label").dataset.t);
    $("close").disabled = false;
    $("review").inert = false;
    if (!$("import-duplicate").hidden) $("import-duplicate").focus();
  }
}

function receiptMetadata(metadata) {
  const store = [];
  const totals = [];
  for (const [field, label] of Object.entries(metadataLabels)) {
    const value = metadata[field];
    if (value == null) continue;
    const numeric = typeof value === "number";
    (numeric ? totals : store).push(
      `<div><dt>${t(label).replace(" (₪)", "")}</dt><dd>${numeric ? money(value) : bdi(value)}</dd></div>`
    );
  }
  const payments = (metadata.payments ?? []).map(({method, amount}) =>
    `<div><dt>${paymentName(method)}</dt><dd>${amount == null ? "—" : money(amount)}</dd></div>`);
  const groups = [["receiptDetails", store], ["receiptSummary", totals], ["payments", payments]]
    .filter(([, rows]) => rows.length);
  if (!groups.length) return "";
  return `<details id="saved-receipt-metadata" class="saved-receipt-metadata" ${panelState.savedReceiptDetails ? "open" : ""}>
    <summary>${t("savedReceiptDetails")}<span class="date-filter-chevron" aria-hidden="true"></span></summary>
    <div class="saved-receipt-meta-groups">${groups.map(([heading, rows]) =>
      `<section><h4>${t(heading)}</h4><dl>${rows.join("")}</dl></section>`).join("")}</div>
  </details>`;
}

function savedReceiptItems(items) {
  return `<ul class="saved-receipt-items">${items.map((item) => `<li>
    <div class="saved-receipt-item"><strong>${bdi(item.name)}</strong>
      <div class="saved-receipt-item-meta"><span>${quantityText(item)}</span>
        ${item.unit_price != null ? `<span>${money(item.unit_price)} ${rateUnit(item)}</span>` : ""}</div>
      ${barcodeText(item)}
    </div>
    <div class="saved-receipt-item-price"><strong>${money(item.amount - item.discount)}</strong>
      ${item.discount ? `<small>${t("lineTotal")} · <s>${money(item.amount)}</s></small>` : ""}</div>
  </li>`).join("")}</ul>`;
}

function savedReceipt(receipt) {
  const {metadata = {}, items, discount, adjustment, purchased_on: date, total} = receipt;
  const itemTotal = items.reduce((sum, item) => sum + item.amount - item.discount, 0);
  return `<div class="saved-receipt">
    <div class="saved-receipt-summary">
      <div class="saved-receipt-paid"><span>${t("savedReceiptTotal")}</span><strong>${money(total)}</strong></div>
      <div class="saved-receipt-facts">
        <span>${icon("calendar")}${showDate(date)}${metadata.purchase_time ? ` <span class="saved-receipt-time"><bdi dir="ltr">${escapeHTML(metadata.purchase_time)}</bdi></span>` : ""}</span>
      </div>
    </div>
    <section aria-labelledby="saved-receipt-items-title">
      <div class="saved-receipt-items-heading">
        <h3 id="saved-receipt-items-title">${t("lineItems")}</h3><span aria-hidden="true">${countFormat.format(items.length)}</span>
      </div>
      ${savedReceiptItems(items)}
      ${discount || adjustment ? `<dl class="saved-receipt-totals">
        <div><dt>${t("itemsSubtotal")}</dt><dd>${money(itemTotal)}</dd></div>
        ${discount ? `<div><dt>${t("receiptDiscount").replace(" (₪)", "")}</dt><dd>${money(-discount)}</dd></div>` : ""}
        ${adjustment ? `<div><dt>${t("adjustment")}</dt><dd>${signedMoney(adjustment)}</dd></div>` : ""}
      </dl>` : ""}
    </section>
    ${receiptMetadata(metadata)}
    <div class="saved-receipt-actions">
      <button type="button" class="button primary" data-edit-receipt>${t("editReceipt")}</button>
      <button type="button" class="link-button delete-receipt-trigger" data-delete-receipt aria-haspopup="dialog">
        <i class="trash-icon" aria-hidden="true"></i>${t("deleteReceipt")}
      </button>
    </div>
  </div>`;
}

const comparisonStoreCount = (count) => t(count === 1 ? "oneComparisonStore" : "comparisonStoreCount")
  .replace("{count}", countFormat.format(count));
const comparisonUnit = (unit) => t({piece: "perPiece", kg: "perKg"}[unit] ?? "unknownUnit");
const productReportPath = (id) => `/api/products/${id}/prices?summary=1`;

function productLinkPanel(product, status) {
  return `<details class="product-links" id="product-links" ${status ? "open" : ""}>
    <summary>${t("linkProducts")}</summary>
    ${product.links.length ? `<h4>${t("linkedProducts")}</h4>
      <ul class="product-link-list">${product.links.map(({id, left_name, right_name}) => `<li>
        <span>${bdi(left_name)} ↔ ${bdi(right_name)}</span>
        <button type="button" class="link-button" data-unlink-product="${id}">${t("unlinkProducts")}</button>
      </li>`).join("")}</ul>` : ""}
    <form id="product-link-search">
      <input name="query" type="search" maxlength="160" dir="auto" required
        aria-label="${t("searchProductToLink")}" placeholder="${t("searchProductToLink")}">
      <button class="button secondary" type="submit">${t("search")}</button>
    </form>
    <p id="product-link-error" class="error" role="alert" hidden></p>
    <p id="product-link-status" class="hint" role="status" ${status ? "" : "hidden"}>${status ? t(status) : ""}</p>
    <div id="product-link-results"></div>
    <div id="product-link-confirmation"></div>
  </details>`;
}

function productPrices({history, stores, product}, linkStatus) {
  if (!history.length) return empty("noPrices", null, "chart");
  const units = ["piece", "kg", null];
  const canRank = units.some((unit) => unit !== null && stores.filter((row) => row.quantity_unit === unit).length > 1);
  return `<section class="price-comparison" aria-labelledby="store-comparison-title">
    <h3 id="store-comparison-title">${t("latestPrices")}</h3>
    <p class="hint">${t("priceHint")}</p>
    ${product ? `<p class="hint">${comparisonStoreCount(product.store_count)}
      ${product.store_count > 1 && !canRank ? `· ${t("differentPriceUnits")}` : ""}</p>` : ""}
    ${units.map((unit) => {
      const rows = stores.filter((row) => row.quantity_unit === unit)
        .sort((a, b) => a.effective_rate - b.effective_rate || a.merchant.localeCompare(b.merchant));
      if (!rows.length) return "";
      const comparable = unit !== null && rows.length > 1;
      const lowest = rows[0].effective_rate;
      return `<div class="store-price-group"><h4>${comparisonUnit(unit)}</h4>
        <ul class="store-price-list">${rows.map((item) => {
          const difference = item.effective_rate - lowest;
          const best = comparable && difference === 0;
          return `<li class="store-price-card${best ? " best-price" : ""}">
            ${best ? `<span class="best-price-label">${t("lowestPrice")}</span>` : ""}
            <div class="price-store"><strong>${bdi(item.merchant)}</strong>
              <small>${showDate(item.purchased_on)}${item.purchase_time ? ` · ${bdi(item.purchase_time)}` : ""}</small></div>
            <div class="price-value"><strong>${money(item.effective_rate)}</strong>
              ${comparable && difference > 0 ? `<small>${t("aboveLowest").replace("{amount}", money(difference))}</small>` : ""}
            </div>
            ${item.quantity_unit ? `<div class="store-price-change">
              ${item.previous_rate == null ? `<small>${t("productFirstPrice")}</small>` : `
                <div class="price-store">
                  <small>${t("productPreviousPrice")} · ${money(item.previous_rate)}</small>
                  <small>${showDate(item.previous_date)}${item.previous_time ? ` · ${bdi(item.previous_time)}` : ""}</small>
                </div>
                ${priceMovement(item.rate_change)}`}
            </div>` : ""}
            ${item.recorded_low != null && item.recorded_low < item.effective_rate
              ? `<small class="store-price-low"><span>${t("recordedLow")} <strong>${money(item.recorded_low)}</strong></span>
                ${showDate(item.recorded_low_date)}</small>` : ""}
          </li>`;
        }).join("")}</ul>
      </div>`;
    }).join("")}
  </section>
  ${product ? productLinkPanel(product, linkStatus) : ""}
  <section class="purchase-history" aria-labelledby="purchase-history-title">
    <h3 id="purchase-history-title">${t("history")}</h3>
    <ul>${history.map((item) => `<li>
    <div class="price-store"><strong>${bdi(item.merchant)}</strong>
      <small>${showDate(item.purchased_on)} · ${quantityText(item)}</small>${printedRate(item)}</div>
    <div class="price-value"><strong>${money(item.effective_rate)}</strong><small>${rateUnit(item)}</small>
      ${item.discount ? `<small>${t("lineDiscount")} · ${money(item.discount)}</small>` : ""}
      ${item.quantity_unit ? priceMovement(item.rate_change) : ""}
    </div>
  </li>`).join("")}</ul></section>`;
}

function renderProductReport(target, report, status) {
  target.productReport = report;
  if (report.product) $("editor-title").textContent = report.product.name;
  target.innerHTML = productPrices(report, status);
  if (status) $("product-links")?.querySelector("summary").focus();
}

async function showDetails(button) {
  const isReceipt = Boolean(button.dataset.receipt);
  openEditor(isReceipt ? t("receipts") : t("history"));
  if (isReceipt) editor.dataset.savedReceipt = "";
  else editor.dataset.productPrices = "";
  const target = $("details");
  const ticket = Symbol();
  target.ticket = ticket;
  try {
    const result = isReceipt ? await api(`/api/receipts/${button.dataset.receipt}`) :
      await api(productReportPath(button.dataset.product));
    if (!editor.open || target.ticket !== ticket) return;
    if (isReceipt) {
      target.receipt = result;
      $("editor-title").textContent = result.merchant;
      target.innerHTML = savedReceipt(result);
      if (result.has_photo) {
        target.prepend($("photo-stage"));
        showReceiptPhoto(receiptPhotoURL(result.id));
      }
    } else {
      target.productId = Number(button.dataset.product);
      $("editor-title").textContent = button.dataset.name;
      renderProductReport(target, result);
    }
    target.hidden = false;
    if (button.dataset.suggestedMatch && result.product) {
      $("product-links").open = true;
      void previewProductLink(button.dataset.suggestedMatch);
    }
  } catch (error) {
    if (editor.open && target.ticket === ticket) message($("editor-error"), error.message);
  }
}

async function searchProductsToLink(event) {
  event.preventDefault();
  const form = event.target;
  const query = form.elements.query.value.trim();
  if (!query) return;
  const panel = $("product-links");
  const ticket = panel.ticket = Symbol();
  $("product-link-results").replaceChildren();
  $("product-link-confirmation").replaceChildren();
  message($("product-link-error"));
  message($("product-link-status"));
  try {
    const params = new URLSearchParams({q: query});
    const products = await api(`/api/products?${params}`);
    if (!panel.isConnected || panel.ticket !== ticket) return;
    const current = $("details").productReport.product;
    const options = products.filter((product) => product.id !== current.id);
    if (!options.length) {
      message($("product-link-status"), "noProductLinksFound");
      return;
    }
    $("product-link-results").innerHTML = options.map((product) => `
      <button type="button" class="product-link-option" data-product-candidate="${product.id}">
        <strong>${bdi(product.name)}</strong>
        <small>${comparisonStoreCount(product.store_count)}${product.barcode ? ` · ${bdi(product.barcode)}` : ""}</small>
      </button>`).join("");
  } catch (error) {
    if (panel.isConnected && panel.ticket === ticket) message($("product-link-error"), error.message);
  }
}

function groupLinkPreview({product, stores}) {
  const rows = new Map();
  for (const {merchant, quantity_unit} of stores) {
    if (!rows.has(merchant)) rows.set(merchant, []);
    rows.get(merchant).push(comparisonUnit(quantity_unit));
  }
  return `<div class="product-link-preview">
    <strong>${product.names.map(bdi).join(" · ")}</strong>
    ${product.barcodes.length ? `<small>${t("barcode")} · ${product.barcodes.map(bdi).join(" · ")}</small>` : ""}
    <ul>${[...rows].map(([store, units]) => `<li>${bdi(store)} · ${units.join(" / ")}</li>`).join("")}</ul>
  </div>`;
}

async function previewProductLink(id) {
  const panel = $("product-links");
  const ticket = panel.ticket = Symbol();
  $("product-link-confirmation").replaceChildren();
  message($("product-link-error"));
  try {
    const candidate = await api(productReportPath(id));
    if (!panel.isConnected || panel.ticket !== ticket) return;
    const current = $("details").productReport;
    if (!candidate.product || candidate.product.id === current.product.id) {
      message($("product-link-error"), "invalid_product_link");
      return;
    }
    const nameOptions = [...new Set([
      current.product.name, candidate.product.name, ...current.product.names, ...candidate.product.names,
    ])];
    $("product-link-confirmation").innerHTML = `<p>${t("confirmSameProduct")}</p>
      <div class="product-link-previews">${groupLinkPreview(current)}${groupLinkPreview(candidate)}</div>
      <form id="confirm-product-link" data-candidate-key="${escapeHTML(candidate.product.key)}">
        <fieldset>
          <legend>${t("productLinkName")}</legend>
          ${nameOptions.map((name) => `<label><input type="radio" name="productName" value="${escapeHTML(name)}" required>
            ${bdi(name)}</label>`).join("")}
        </fieldset>
        <button type="submit" class="button primary" disabled>${t("confirmProductLink")}</button>
      </form>`;
    $("confirm-product-link").querySelector("input").focus();
  } catch (error) {
    if (panel.isConnected && panel.ticket === ticket) message($("product-link-error"), error.message);
  }
}

async function changeProductLink({candidateKey, name, unlinkId}) {
  const target = $("details");
  const productId = target.productId;
  const panel = $("product-links");
  const ticket = panel.ticket = Symbol();
  panel.inert = true;
  message($("product-link-error"));
  try {
    if (unlinkId) {
      await api(`/api/product-links/${unlinkId}`, {method: "DELETE", headers: postHeaders});
    } else {
      await api("/api/product-links", {
        method: "POST", headers: {...postHeaders, "Content-Type": "application/json"},
        body: JSON.stringify({keys: [target.productReport.product.key, candidateKey], name}),
      });
    }
    const report = await api(productReportPath(productId));
    if (panel.isConnected && panel.ticket === ticket) {
      renderProductReport(target, report, unlinkId ? "productUnlinked" : "productLinked");
    }
    void loadProducts();
    void loadLinkSuggestions();
  } catch (error) {
    if (panel.isConnected && panel.ticket === ticket) message($("product-link-error"), error.message);
  } finally {
    panel.inert = false;
  }
}

function confirmDeletion(receipt) {
  deletion = receipt ? {
    path: `/api/receipts/${receipt.id}`, title: "deleteReceipt", help: "deleteReceiptHelp",
    pending: "deletingReceipt", error: "deleteReceiptFailed", success: "deletedReceipt",
  } : {
    path: "/api/settings/data", title: "deleteAllData", help: "deleteAllDataHelp",
    pending: "deletingAllData", error: "deleteAllDataFailed", success: "deletedAllData", reset: true,
  };
  $("delete-title").textContent = t(deletion.title);
  $("delete-help").textContent = t(deletion.help);
  $("confirm-delete").textContent = t(deletion.title);
  const summary = $("delete-summary");
  summary.hidden = !receipt;
  summary.innerHTML = receipt ? `${bdi(receipt.merchant)} · ${showDate(receipt.purchased_on)} · ${money(receipt.total)}` : "";
  message($("delete-error"));
  deleteDialog.showModal();
}

function editSavedReceipt(receipt) {
  const decimalMoney = (value) => value == null ? "" : (value / 100).toFixed(2);
  const metadata = Object.fromEntries(Object.entries(receipt.metadata ?? {}).map(([key, value]) => [
    key, typeof value === "number" ? decimalMoney(value) : value,
  ]));
  if (metadata.payments) {
    metadata.payments = metadata.payments.map((payment) => ({...payment, amount: decimalMoney(payment.amount)}));
  }
  openEditor(t("editReceipt"));
  openReview({
    receiptId: receipt.id,
    hasPhoto: receipt.has_photo,
    merchant: receipt.merchant,
    date: receipt.purchased_on,
    total: decimalMoney(receipt.total),
    discount: decimalMoney(receipt.discount),
    metadata,
    items: receipt.items.map((item) => ({
      ...item,
      amount: decimalMoney(item.amount),
      discount: decimalMoney(item.discount),
      unit_price: decimalMoney(item.unit_price),
    })),
  });
  $("merchant").focus();
}

$("details").addEventListener("click", (event) => {
  const candidate = event.target.closest("[data-product-candidate]");
  const unlink = event.target.closest("[data-unlink-product]");
  if (candidate) void previewProductLink(candidate.dataset.productCandidate);
  if (unlink) void changeProductLink({unlinkId: unlink.dataset.unlinkProduct});
  const receipt = $("details").receipt;
  if (!receipt) return;
  if (event.target.closest("[data-edit-receipt]")) editSavedReceipt(receipt);
  if (event.target.closest("[data-delete-receipt]")) confirmDeletion(receipt);
});
$("details").addEventListener("submit", (event) => {
  if (event.target.id === "product-link-search") void searchProductsToLink(event);
  if (event.target.id === "confirm-product-link") {
    event.preventDefault();
    const form = event.target;
    const name = new FormData(form).get("productName");
    if (name) void changeProductLink({candidateKey: form.dataset.candidateKey, name});
  }
});
$("details").addEventListener("change", (event) => {
  const form = event.target.form;
  if (form?.id === "confirm-product-link") form.querySelector("button").disabled = false;
});
$("details").addEventListener("toggle", (event) => {
  if (event.target.id !== "saved-receipt-metadata" || !event.target.isConnected) return;
  panelState.savedReceiptDetails = event.target.open;
  rememberPanelState();
}, true);
$("delete-all-data").addEventListener("click", () => confirmDeletion());
$("cancel-delete").addEventListener("click", () => deleteDialog.close());
deleteDialog.addEventListener("cancel", (event) => {
  if ($("confirm-delete").disabled) event.preventDefault();
});
deleteDialog.addEventListener("close", () => {
  if (deleteDialog.open) return;
  deletion = undefined;
  $("delete-summary").replaceChildren();
  message($("delete-error"));
});
$("delete-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const request = deletion;
  const confirm = $("confirm-delete");
  const cancel = $("cancel-delete");
  if (!request || confirm.disabled) return;
  confirm.disabled = cancel.disabled = true;
  confirm.textContent = t(request.pending);
  message($("delete-error"));
  try {
    const preferences = await api(request.path, {method: "DELETE", headers: postHeaders});
    deleteDialog.close();
    if (request.reset) {
      clearDraft();
      panelState.comparisonDetail = null;
      panelState.savedReceiptDetails = false;
      panelState.trendRange = "6m";
      try { localStorage.removeItem(dashboardPanelsKey); } catch {}
      month = localDate().slice(0, 7);
      receiptMonth = null;
      comparisonMonth = undefined;
      applyPreferences(preferences);
    } else {
      dismissEditor();
    }
    $("page-title").focus({preventScroll: true});
    showReceiptNotice(request.success);
    await render();
  } catch {
    message($("delete-error"), request.error);
  } finally {
    confirm.disabled = cancel.disabled = false;
    if (deleteDialog.open) {
      confirm.textContent = t(request.title);
      confirm.focus();
    }
  }
});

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
$("price-alert-settings").addEventListener("submit", async (event) => {
  event.preventDefault();
  const form = event.currentTarget;
  const status = $("price-alert-settings-status");
  const settings = {
    increases: form.elements.increases.checked, decreases: form.elements.decreases.checked,
    threshold: form.elements.threshold.valueAsNumber, min_purchases: form.elements.min_purchases.valueAsNumber,
  };
  form.inert = true;
  message(status);
  try {
    await api("/api/price-alerts/settings", {
      method: "POST", headers: {...postHeaders, "Content-Type": "application/json"}, body: JSON.stringify(settings),
    });
    message(status, "alertSettingsSaved");
  } catch (error) {
    message(status, error.message);
  } finally {
    form.inert = false;
  }
});
$("previous").addEventListener("click", () => shiftMonth(-1));
$("receipt-all-dates").addEventListener("click", () => selectReceiptMonth(null));
$("receipt-current-month").addEventListener("click", () => selectReceiptMonth(localDate().slice(0, 7)));
$("receipt-month-choice").addEventListener("click", (event) => openMonthPicker(event.currentTarget));
$("next").addEventListener("click", () => shiftMonth(1));
$("month").addEventListener("click", (event) => openMonthPicker(event.currentTarget));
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
  const trigger = monthPickerTrigger && $(monthPickerTrigger.id);
  if (trigger?.getClientRects().length) trigger.focus({preventScroll: true});
});
monthPicker.addEventListener("click", (event) => {
  if (event.target !== monthPicker) return;
  const bounds = monthPicker.getBoundingClientRect();
  if (event.clientX < bounds.left || event.clientX > bounds.right
      || event.clientY < bounds.top || event.clientY > bounds.bottom) monthPicker.close();
});
$("view").addEventListener("click", (event) => {
  if (event.target.closest("[data-all-receipts]")) receiptMonth = null;
  const button = event.target.closest("button");
  if (button?.matches("[data-receipt], [data-product]")) showDetails(button);
  if (button?.hasAttribute("data-retry-store")) {
    const store = button.closest(".store-history");
    store.querySelector("summary").focus({preventScroll: true});
    void loadStorePurchases(store);
  }
  if (button?.hasAttribute("data-dismiss-suggestion")) void dismissLinkSuggestion(button);
  if (button?.id === "comparison-month-choice") openMonthPicker(button);
  if (button?.id === "edit-budget") openBudgetDialog(button);
  if (button?.id === "more-price-alerts") void loadPriceAlerts(true);
  if (button?.id === "read-price-alerts") {
    button.disabled = true;
    api("/api/price-alerts/read", {method: "POST", headers: postHeaders})
      .then(() => loadPriceAlerts())
      .catch((error) => button.isConnected && message($("price-alert-list-error"), error.message))
      .finally(() => { button.disabled = false; });
  }
});
$("view").addEventListener("toggle", (event) => {
  const store = event.target;
  if (store.matches(".store-history[open]")) void loadStorePurchases(store);
}, true);
$("view").addEventListener("change", (event) => {
  if (event.target.id === "spending-trend-range") void changeSpendingRange(event.target);
});
budgetDialog.addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (button?.matches("#close-budget-dialog, #cancel-budget-dialog")) budgetDialog.close();
  if (button?.hasAttribute("data-remove-budget")) {
    button.closest("[data-budget-category]").remove();
    updateBudgetCategoryPicker();
    $("budget-category-select").focus();
  }
});
function updateBudgetCategoryPicker() {
  const active = new Set([...$("budget-category-fields").children].map((row) => row.dataset.budgetCategory));
  $("budget-category-picker").hidden = active.size === categoryKeys.length;
  $("budget-category-select").innerHTML = availableBudgetCategories(active);
}
budgetDialog.addEventListener("change", (event) => {
  const select = event.target;
  if (select.id !== "budget-category-select" || !categoryKeys.includes(select.value)) return;
  const category = select.value;
  $("budget-category-fields").insertAdjacentHTML("beforeend", budgetCategoryField(category));
  updateBudgetCategoryPicker();
  $("budget-form").elements.namedItem(category).focus();
});
$("view").addEventListener("toggle", (event) => {
  const panel = event.target;
  if (!panel.isConnected || !panel.hasAttribute("data-comparison-detail")) return;
  panelState.comparisonDetail = panel.parentElement.querySelector("details[open]")?.dataset.comparisonDetail ?? null;
  rememberPanelState();
}, true);
budgetDialog.addEventListener("cancel", (event) => {
  if ($("save-budgets").disabled) event.preventDefault();
});
budgetDialog.addEventListener("close", () => {
  if (budgetDialog.open) return;
  $("budget-fields").replaceChildren();
  message($("budget-error"));
});
$("budget-form").addEventListener("submit", async (event) => {
  const form = event.target;
  event.preventDefault();
  const save = $("save-budgets");
  const close = $("close-budget-dialog");
  const cancel = $("cancel-budget-dialog");
  if (!budgetDialog.open || save.disabled) return;
  const changes = Object.fromEntries([...form.querySelectorAll("input")]
    .filter((field) => field.value !== field.defaultValue).map((field) => [field.name, field.value || null]));
  for (const category of form.dataset.savedCategories.split(",").filter(Boolean)) {
    if (!form.elements.namedItem(category)) changes[category] = null;
  }
  const selectedMonth = form.dataset.month;
  save.disabled = close.disabled = cancel.disabled = true;
  save.textContent = t("savingBudgets");
  $("budget-fields").inert = true;
  message($("budget-error"));
  try {
    const budgets = await api(`/api/budgets?month=${encodeURIComponent(selectedMonth)}`, {
      method: "POST", headers: {...postHeaders, "Content-Type": "application/json"}, body: JSON.stringify(changes),
    });
    const trigger = $("edit-budget");
    if (trigger?.dataset.month === selectedMonth) {
      trigger.budgets = budgets;
      trigger.textContent = t(budgets.length ? "editBudgets" : "setBudgets");
      $("budget-progress").innerHTML = budgetProgress(budgets);
      message($("budget-status"), "budgetsSaved");
    }
    budgetDialog.close();
  } catch (error) {
    const status = $("budget-error");
    message(status, error.message);
    status.focus();
  } finally {
    save.disabled = close.disabled = cancel.disabled = false;
    save.textContent = t("saveBudgets");
    $("budget-fields").inert = false;
  }
});
$("add").addEventListener("click", openCapture);
$("close").addEventListener("click", dismissEditor);
editor.addEventListener("cancel", (event) => {
  event.preventDefault();
  if (!saving) dismissEditor();
});
editor.addEventListener("close", resetEditor);
$("manual").addEventListener("click", () => { message($("editor-error")); openReview(); });
$("camera").addEventListener("change", (event) => scanReceipt({file: event.target.files[0]}));
$("upload").addEventListener("change", (event) => scanReceipt({file: event.target.files[0]}));
$("attach-photo").addEventListener("change", ({target}) => {
  const file = target.files[0];
  target.value = "";
  if (!file) return;
  if (file.size > 15.9 * 1024 * 1024) {
    message($("editor-error"), "image_size");
    $("editor-error").scrollIntoView({block: "nearest"});
    return;
  }
  message($("editor-error"));
  attachReceiptPhoto(file);
});
$("import-file").addEventListener("change", (event) => scanReceipt({file: event.target.files[0], importing: true}));
$("email-import").addEventListener("submit", (event) => {
  event.preventDefault();
  const emailText = $("email-body").value.trim();
  if (emailText) void scanReceipt({emailText, importing: true});
  else message($("editor-error"), "invalid_email_import");
});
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
  refreshReceiptReview();
});
$("items").addEventListener("click", (event) => {
  const remove = event.target.closest("[data-remove]");
  if (!remove) return;
  const row = remove.closest(".item");
  const neighbor = row.nextElementSibling || row.previousElementSibling;
  row.remove();
  (neighbor?.querySelector("[data-remove]") || $("add-item")).focus();
  refreshReceiptReview();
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
$("review").addEventListener("input", refreshReceiptReview);
$("review").addEventListener("submit", submit);
$("save-import-anyway").addEventListener("click", (event) => submit(event, true));
installPullToRefresh({
  canStart: () => !saving && !scanRequest,
  confirmRefresh: () => location.hash !== "#settings" || window.confirm(language === "he"
    ? "לטעון מחדש את מעקב הקניות? שינויים שלא נשמרו עלולים ללכת לאיבוד."
    : "Reload Shekel Tracker? Unsaved changes may be lost."),
  label: (phase) => {
    if (language === "he") return phase === "release" ? "שחררו לרענון" : "משכו לרענון";
    return phase === "release" ? "Release to refresh" : "Pull to refresh";
  },
});

try {
  applyPreferences(await api("/api/settings"));
} catch {
  applyTheme();
  applyLanguage();
  message($("settings-status"), "settingsLoadError");
}
void loadScanModels();
let initialHash;
do {
  initialHash = location.hash;
  await render();
} while (initialHash !== location.hash);
window.addEventListener("hashchange", render);
restoreDraft();
if ("serviceWorker" in navigator) navigator.serviceWorker.register("/sw.js").catch(() => {});
