# Import both files and check which greeting gets printed.

import greeting
import guarded_greeting

print("Name of the second module:", guarded_greeting.__name__)
print(guarded_greeting.greet("Aman"))
