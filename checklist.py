steps=[
("1. Preparation","Verify contacts, backups, logging, and tools."),
("2. Identification","Confirm the incident, collect indicators, assess scope."),
("3. Containment","Isolate affected systems and preserve evidence."),
("4. Eradication","Remove malware, patch vulnerabilities, reset credentials."),
("5. Recovery","Restore systems, monitor for recurrence."),
("6. Lessons Learned","Document timeline and improve controls.")
]
print("=== Incident Response Checklist ===\n")
for title,desc in steps:
    print(f"{title}\n  - {desc}\n")
