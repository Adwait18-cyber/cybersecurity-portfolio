from src.password_checkup import assess_password

def test_long_mixed_password_passes_all_checks():
    result = assess_password("A-long-Test-phrase-2026!")
    assert result["passed"] == result["total"]

def test_short_password_fails_length_check():
    result = assess_password("abc")
    assert result["checks"]["at_least_12_characters"] is False
