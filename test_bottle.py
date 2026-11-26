from bottle import raw_material

def test_bottles():
    assert raw_material(100, 50) == 5

def test_bottles_another():
    assert raw_material(200, 100) == 20

def test_bottles_more():
    assert raw_material(500, 200) == 100