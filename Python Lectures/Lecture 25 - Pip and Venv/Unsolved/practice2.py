# (Combines: Lecture 20 error handling) -- Write a small program that tries import requests inside a try/except ImportError, printing a friendly message telling the user to run pip install requests if it's missing -- test this both with and without the package installed.
try:
    import requests
    print("requests is installed")
except ImportError:
    print("requests is missing, run: pip install requests")
