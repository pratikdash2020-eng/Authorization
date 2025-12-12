def admin_required(func):
    def wrapper(user):
        if user != "admin":
            print("Access denied!")
            return
        return func(user)
    return wrapper

@admin_required
def delete_data(user):
    print("Data deleted.")

delete_data("guest")
delete_data("admin")


