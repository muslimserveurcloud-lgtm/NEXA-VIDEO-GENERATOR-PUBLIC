"""Social publishing integration boundary.

Meta and TikTok publishing require approved apps, OAuth scopes, account eligibility,
and platform-specific API review. This module deliberately does not fake publication.
"""
class SocialPublishingNotConfigured(RuntimeError):
    pass
