def mask_secret(secret, visible_chars=4):
  if len(secret) < visible_chars * 2:
    return "***MASKED***"
  return (
    secret[:4] + "****" + secret[-4:]
  )
