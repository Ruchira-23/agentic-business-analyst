from activity import track_activity, get_activity
from analytics import percent_change
from datatools import get_revenue
from pprint import pprint

# Simulate a dashboard calculation.
percent_change(100, 120)

# Simulate an agent request.
with track_activity():
    get_revenue("June", "Home Care")
    get_revenue("July", "Home Care")
    percent_change(1000000, 800000)

    saved_log = get_activity()

print("Saved agent activity:")
pprint(saved_log)

print("Activity outside tracking:")
print(get_activity())