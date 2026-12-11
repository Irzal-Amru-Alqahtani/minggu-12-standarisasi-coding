from main import kurang, tambah


def test_tambah_positif():
    assert tambah(2, 3) == 5


def test_tambah_dengan_nol():
    assert tambah(5, 0) == 5


def test_tambah_negatif():
    assert tambah(-2, -3) == -5


def test_kurang_positif():
    assert kurang(5, 3) == 2


def test_kurang_dengan_hasil_negatif():
    assert kurang(2, 5) == -3


def test_kurang_dengan_nol():
    assert kurang(5, 0) == 5
