def find_routes(flights, from_city, to_city):
    direct = []
    connecting = []

    # Direct flights
    for f in flights:
        if f["from"] == from_city and f["to"] == to_city:
            direct.append([f])

    if direct:
        return {
            "type": "direct",
            "routes": direct
        }

    # Connecting flights (1 stop)
    for f1 in flights:
        if f1["from"] == from_city:
            hub = f1["to"]
            for f2 in flights:
                if f2["from"] == hub and f2["to"] == to_city:
                    connecting.append([f1, f2])

    return {
        "type": "connecting",
        "routes": connecting
    }
