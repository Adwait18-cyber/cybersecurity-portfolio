from src.cybersentinel import AuthEvent, parse_line, detect_repeated_failures

def test_parse_valid_line():
    event = parse_line("2026-01-01T09:00:00Z user=alex ip=192.0.2.10 status=FAIL")
    assert event == AuthEvent("2026-01-01T09:00:00Z", "alex", "192.0.2.10", "FAIL")

def test_parse_invalid_line():
    assert parse_line("bad line") is None

def test_detect_repeated_failures():
    events = [
        AuthEvent("t1", "alex", "192.0.2.10", "FAIL"),
        AuthEvent("t2", "alex", "192.0.2.10", "FAIL"),
        AuthEvent("t3", "alex", "192.0.2.10", "FAIL"),
        AuthEvent("t4", "alex", "192.0.2.10", "SUCCESS"),
    ]
    assert detect_repeated_failures(events, 3) == [
        {"user": "alex", "ip": "192.0.2.10", "failed_attempts": 3}
    ]

def test_threshold_must_be_positive():
    try:
        detect_repeated_failures([], 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")
