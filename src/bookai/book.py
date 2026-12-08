class Book :
  def __init__(self, title: str, author: str, year: int, isbn: str) -> None :
    self._title = title
    self._author = author
    self._isbn = isbn
    self._year = year
    self._is_available = True

  def title(self) -> str :
    return self._title

  def author(self) -> str :
    return self._author

  def year(self) -> int :
    return self._year

  def isbn(self) -> str :
    return self._isbn

  def is_available(self) -> bool :
    return self._is_available

  def borrow(self) -> None :
    self._is_available = False

  def return_book(self) -> None :
    self._is_available = True