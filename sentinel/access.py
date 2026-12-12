USER_ROLES = {
    "Fred":"CEO",
    "Charles": "driver",
    "erali":"cybersecurity"
}
FOLDER_ALLOWED = {
    "telemetry": ["driver", "cybersecurity"],
    "vip": ["CEO"],
}


def get_role(user):
    return USER_ROLES.get(user, "unknown")

def is_allowed(user, path):
    role = get_role(user)
    for folder, allowed in FOLDER_ALLOWED.items():
        if folder in path: 
            return role in allowed 
    return True 
