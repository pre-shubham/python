from functools import wraps

def require_admine(func):
    @wraps(func)
    def wrapper(user_role):
        if user_role != 'admine':
            print("Accesse denine")
        else:
            return func(user_role)
    return wrapper

@require_admine
def user(role):
    print(f"Access role granteed: {role}")

user("selles")
user("admine")
