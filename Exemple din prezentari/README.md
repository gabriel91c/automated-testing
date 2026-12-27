# Exemple din prezentări · Automated Testing

Exemplu textual din Python 3.0 Lesson26 RO.pptx, slide 4.

~~~text
import pytest

@pytest.mark.parametrize("a, b, rezultat", [
    (2, 3, 5),
    (10, 5, 15),
    (0, 0, 0)
])
def test_adunare(a, b, rezultat):
    assert adunare(a, b) == rezultat
~~~
