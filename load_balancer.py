servers = ["Server-A", "Server-B", "Server-C"]
current_index = 0

def assign_server():
    global current_index
    server = servers[current_index]
    current_index = (current_index + 1) % len(servers)
    return server
