# travel_log = {
#     "France": ["Paris", "Lille"]
# }

# print(travel_log["France"][1])

travel_log = {
    "France": {
        "visits": 2,
        "cities": ["Paris", "Lille"]
    }
}

print(travel_log["France"]["visits"])
print(travel_log["France"]["cities"][0])