"""
🔥 SuperCool Gateway — Configuración
"""

# URL de la página de pago
PAYMENT_PAGE_URL = "https://buy.stripe.com/3cI4gzbtkfNcc3uboq7ol19"

# Headers estándar para Playwright
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36",
    "Accept": "application/json",
    "Accept-Language": "es-US,es-419;q=0.9,es;q=0.8",
}

# Selectores CSS (obtenidos de la página real)
SELECTORS = {
    "card_number": "input#cardNumber",
    "card_expiry": "input#cardExpiry",
    "card_cvc": "input#cardCvc",
    "billing_postal": "input#billingPostalCode",
    "submit_button": "button.SubmitButton",
    "result_message": "span[role='alert']",
}

# Configuración de Playwright
BROWSER_CONFIG = {
    "headless": True,
    "args": [
        "--no-sandbox",
        "--disable-setuid-sandbox",
        "--disable-dev-shm-usage",
        "--disable-gpu",
    ]
}
