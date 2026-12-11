# Agnes provider

The adapter uses the configured base URL and a text-to-video create request, then polls
the documented Agnes status endpoint. Confirm the current API model identifier, request
fields, and response shape against your Agnes account documentation before production.
Do not retry ambiguous create requests blindly: a timeout may happen after a job was created.
