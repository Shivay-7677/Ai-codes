api_usage = {
   "user1": [10, 20, 30, 50, 55, 58],
   "user2": [15, 70],
   "user3": [5, 10, 15, 20, 25, 30, 35]
}
limit = 5
window = 60
monitor = {}
for user, timestamps in api_usage.items():
   timestamps.sort()
   total_requests = len(timestamps)
   blocked = False
   first_violation = None
   left = 0
   for right in range(total_requests):
       if timestamps[right] < 0:
           raise ValueError("Invalid timestamp")
       while timestamps[right] - timestamps[left] >= window:
           left += 1
       if right - left + 1 > limit:
           blocked = True
           first_violation = (
               timestamps[left],
               timestamps[right]
           )
           break
   monitor[user] = {
       "total_requests": total_requests,
       "blocked": blocked,
       "first_violation_window": first_violation
   }

print("API RATE LIMIT MONITORING REPORT")
print("--------------")
for user, details in monitor.items():
   print("User:", user)
   print("Total Requests:", details["total_requests"])
   print("Blocked:", details["blocked"])
   print("First Violation:", details["first_violation_window"])
   print()
violators = [user for user, details in monitor.items()
   if details["blocked"]]
print("Users Violating Rate Limit:", violators)
print("Total Violators:", len(violators))
