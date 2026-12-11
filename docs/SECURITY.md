# Security checklist

- Never commit `.env` or paste tokens into public chats.
- Keep `MASTER_ENCRYPTION_KEY` stable and backed up securely; changing it makes stored provider
  keys unreadable.
- Give the Telegram bot only the channel permissions it needs.
- Rotate leaked API tokens through the provider's official console.
- Add rate limits, abuse monitoring, and admin audit events before public launch.
- Do not use multiple keys to evade provider quotas or restrictions.
