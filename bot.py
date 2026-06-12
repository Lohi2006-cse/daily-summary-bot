from datetime import datetime

today = datetime.now().strftime("%d-%m-%Y")

summary = f"""
Daily Summary
Date: {today}

Bot executed successfully!
"""

with open("summary.txt", "w") as file:
    file.write(summary)

print("Summary created successfully!")