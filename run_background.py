import threading

def run_in_background(fn, *args, **kwargs):
    """
    Starts a function asynchronously on another thread.
    Returns the thread object.
    """
    t = threading.Thread(target=fn, args=args, kwargs=kwargs, daemon=True)
    t.start()
    return t
