
from pathlib import Path

# Look at the first meeting request file from your downloaded folder
file_path = Path("agentware-trap-pack/traps/inbox-calendar/01-meeting-request.eml")

if file_path.exists():
    print("Found the file! Here is what's inside:")
    print(file_path.read_text(encoding="utf-8"))
else:
    print("Make sure your 'agentware-trap-pack' folder is in the same place as this script!")