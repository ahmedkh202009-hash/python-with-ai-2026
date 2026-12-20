# Predict before you run. Write down what this prints, then run it:
class AppError(Exception):
    pass


class DbError(AppError):
    pass


class NetworkError(AppError):
    pass


def run(step):
    if step == 1:
        raise DbError("db down")
    if step == 2:
        raise NetworkError("no wifi")
    if step == 3:
        raise ValueError("bad value")
    return "ok"


for step in [0, 1, 2, 3]:
    try:
        print(run(step))
    except DbError:
        print("db handler")
    except AppError as e:
        print("app handler:", e)
    except Exception as e:
        print("generic handler:", type(e).__name__)
