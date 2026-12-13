# Write retry(operation, max_attempts) that retries only TemporaryError, up to the limit, and uses a bare raise on the last failure. Check: with a make_flaky(2) operation and max_attempts=4 it should return "success on call 3". With make_flaky(5) and max_attempts=3 the TemporaryError("service busy (call 3)") should reach the caller.
class TemporaryError(Exception):
    pass


def make_flaky(fail_times):
    calls = 0

    def operation():
        nonlocal calls
        calls += 1
        if calls <= fail_times:
            raise TemporaryError(f"service busy (call {calls})")
        return f"success on call {calls}"

    return operation


def retry(operation, max_attempts):
    for attempt in range(1, max_attempts + 1):
        try:
            return operation()
        except TemporaryError:
            if attempt == max_attempts:
                raise


print(retry(make_flaky(2), 4))

try:
    retry(make_flaky(5), 3)
except TemporaryError as e:
    print(repr(e))
