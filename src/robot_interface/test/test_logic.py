from robot_interface.logic import direction

def test_direction():
    assert direction(0,480)==1
    assert direction(479,480)==-1
    assert direction(240,480)==0
    assert direction(230,480,20)==0
    assert direction(219,480,20)==1
