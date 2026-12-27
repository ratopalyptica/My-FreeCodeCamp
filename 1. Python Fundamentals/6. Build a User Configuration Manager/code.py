def add_setting(settings, pair):
    key, value = pair[0].lower(), pair[1].lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    settings[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings, pair):
    key, value = pair[0].lower(), pair[1].lower()
    
    if key not in settings:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."
    
    settings[key] = value
    return f"Setting '{key}' updated to '{value}' successfully!"

def delete_setting(settings, key):
    key = key.lower()
    print(key)

    if key not in settings:
        return "Setting not found!"

    settings.pop(key)
    return f"Setting '{key}' deleted successfully!"

def view_settings(settings):
    if not settings:
        return "No settings available."
    
    output = "Current User Settings:\n"

    for key, value in settings.items():
        output += f"{key.capitalize()}: {value}\n"

    return output


test_settings = {
    "theme": "dark",
    "notifications": "enabled",
    "volume": "high"
}

print(delete_setting(test_settings, "Theme"))
print(view_settings(test_settings))