"""
When you physically exercise to strengthen your heart, you
should maintain your heart rate within a range for at least 20
minutes. To find that range, subtract your age from 220. This
difference is your maximum heart rate per minute. Your heart
simply will not beat faster than this maximum (220 - age).
When exercising to strengthen your heart, you should keep your
heart rate between 65% and 85% of your heart’s maximum rate.
"""

age = int(input("Enter your age: "))
max_heart_rate = 220 - age
min_target_heart_rate = max_heart_rate * 0.65
max_target_heart_rate = max_heart_rate * 0.85
print(f"Your target heart rate is between {min_target_heart_rate:.1f} and {max_target_heart_rate:.1f} beats per minute.")
# Example output:
# Enter your age: 22
# Your target heart rate is between 127.7 and 167.3 beats per minute.
 