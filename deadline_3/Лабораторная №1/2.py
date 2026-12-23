from functools import wraps


def make_bold(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"

    return wrapper


@make_bold
def get_text():
    return "Hello, World!"


if __name__ == "__main__":
    print(get_text())
