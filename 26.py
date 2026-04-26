class MyError(Exception):
    pass

try:
    raise MyError("Custom Error")
except MyError as e:
    print(e)
finally:
    print("Done")