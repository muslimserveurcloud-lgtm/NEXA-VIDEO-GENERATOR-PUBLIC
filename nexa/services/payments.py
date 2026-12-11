"""Payment provider adapter boundary.

No payment provider is activated by default. Implement and verify a provider adapter
before accepting real payments; never mark an order paid based only on a client callback.
"""
class PaymentProviderNotConfigured(RuntimeError):
    pass
