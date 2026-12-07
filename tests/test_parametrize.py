import pytest

@pytest.mark.smoke
@pytest.mark.parametrize(
    "age, expected",
    [
        (17, False),
        (18, True),
        (19, True),
        (11, False)
    ],
    ids=["underage", "border_18", "Test_19", "Test_11" ],
)
def test_adult_access(age, expected):
    assert (age >= 18) == expected