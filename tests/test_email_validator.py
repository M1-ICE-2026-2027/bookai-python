import pytest
from bookai.email_validator import EmailValidator

@pytest.mark.parametrize("email", [
  "hani@example.com",
  "hani.winter@example.com",
  "hani+library@example.com",
  "hani_winter-42@example.co.uk",
  "hani@mail.univ-tlse2.fr",
  "HANI@EXAMPLE.COM",
])
def test_valid_email_is_accepted(email: str) -> None :
  result = EmailValidator.is_valid(email)

  assert result is True

@pytest.mark.parametrize("email", [
  pytest.param("", id = "vide"),
  pytest.param("hani.example.com", id = "sans arobase"),
  pytest.param("hani@@example.com", id = "double arobase"),
  pytest.param("@example.com", id = "partie locale vide"),
  pytest.param(".hani@example.com", id = "point au début de la partie locale"),
  pytest.param("hani.@example.com", id = "point à la fin de la partie locale"),
  pytest.param("hani..winter@example.com", id = "points consécutifs dans la partie locale"),
  pytest.param("hani@", id = "domaine vide"),
  pytest.param("hani@example", id = "sans TLD"),
  pytest.param("hani@example.c", id = "TLD d'une lettre"),
  pytest.param("hani@example.c0m", id = "chiffre dans le TLD"),
  pytest.param("hani@.example.com", id = "domaine commençant par un point"),
  pytest.param("hani@example..com", id = "points consécutifs dans le domaine"),
  pytest.param("hani@-example.com", id = "label commençant par un tiret"),
  pytest.param("hani@example-.com", id = "label finissant par un tiret"),
  pytest.param("hani@exa_mple.com", id = "underscore dans le domaine"),
  pytest.param("hani winter@example.com", id = "espace"),
  pytest.param("hani@example.com\n", id = "retour à la ligne final"),
])
def test_invalid_email_is_rejected(email: str) -> None :
  result = EmailValidator.is_valid(email)

  assert result is False

def test_domain_label_of_63_characters_is_accepted() -> None :
  email = "hani@" + "a" * 63 + ".com"
  result = EmailValidator.is_valid(email)

  assert result is True

def test_domain_label_longer_than_63_characters_is_rejected() -> None :
  email = "hani@" + "a" * 64 + ".com"
  result = EmailValidator.is_valid(email)

  assert result is False

def test_local_part_longer_than_64_characters_is_rejected() -> None :
  email = "a" * 65 + "@example.com"
  result = EmailValidator.is_valid(email)
  
  assert result is False

def test_email_longer_than_254_characters_is_rejected() -> None :
  email = "hani@" + ("a" * 60 + ".") * 5 + "com"
  result = EmailValidator.is_valid(email)

  assert result is False