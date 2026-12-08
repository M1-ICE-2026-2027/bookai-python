import re

class EmailValidator :
  _LOCAL_PART = r"[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*"
  _DOMAIN_LABEL = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
  _TOP_LEVEL_DOMAIN = r"[A-Za-z]{2,63}"
  PATTERN = re.compile(rf"(?P<local_part>{_LOCAL_PART})@(?:{_DOMAIN_LABEL}\.)+{_TOP_LEVEL_DOMAIN}")
  MAX_LENGTH = 254
  MAX_LOCAL_PART_LENGTH = 64

  @staticmethod
  def is_valid(email: str) -> bool :
    match = EmailValidator.PATTERN.fullmatch(email)
    
    return (match is not None
      and len(email) <= EmailValidator.MAX_LENGTH
      and len(match["local_part"]) <= EmailValidator.MAX_LOCAL_PART_LENGTH)