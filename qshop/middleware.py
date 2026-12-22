from .models import Currency
from .qshop_settings import REDIRECT_CLASS
from sitemenu.sitemenu_settings import SERVER_CACHE_DIR


class CurrencyMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        currency_code = request.GET.get('currency')
        if currency_code and Currency.objects.filter(code=currency_code).exists():
            request.session['currency'] = currency_code
            if SERVER_CACHE_DIR:
                request._server_cache = {'set_cookie': True}
            return REDIRECT_CLASS(request.path)

        currency = Currency.objects.filter(code=request.session.get('currency')).first()
        if currency is None:
            currency = Currency.get_default_currency_notoverloadable()
            request.session['currency'] = currency.code

        with Currency.override(currency):
            return self.get_response(request)
