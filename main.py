class RateLimiter:
    def __init__(self, max_calls):
        self.max_calls = max_calls
        self.calls = 0

    def __call__(self):
        if self.calls >= self.max_calls:
            raise RuntimeError("Rate limit exceeded")
        self.calls += 1
        return "Allowed"

limiter = RateLimiter(3)

assert limiter() == "Allowed"
assert limiter() == "Allowed"
assert limiter() == "Allowed"


try:
    limiter()
except RuntimeError:
    assert True