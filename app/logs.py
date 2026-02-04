logs = []

def add_log(data):
    logs.append(data)
    return logs[-50:]  # keep last 50