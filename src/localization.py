import locale
from datamodels import Price
from number_tools import round_decimal, normalize_price, sqrt_price


def _safe_set_locale():
    candidates = ["en_US.UTF-8", "en_US.utf8", "ru_RU.UTF-8", ""]
    for loc in candidates:
        try:
            locale.setlocale(locale.LC_ALL, loc)
            return True
        except Exception:
            continue
    return False


def local_currency_format(price: Price):
    if not _safe_set_locale():
        return f"{price.amount:.2f} {price.currency}"
    try:
        return locale.currency(price.amount, grouping=True)
    except Exception:
        return f"{price.amount:.2f} {price.currency}"


def local_number_format(value):
    if not _safe_set_locale():
        return f"{value:.2f}"
    try:
        return locale.format_string("%.2f", value, grouping=True)
    except Exception:
        return f"{value:.2f}"


def localized_price_summary(price: Price):
    total = normalize_price(price.amount)
    root_value = sqrt_price(price.amount)
    return {
        "formatted": local_currency_format(price),
        "normalized": local_number_format(total),
        "sqrt": local_number_format(root_value)
    }
