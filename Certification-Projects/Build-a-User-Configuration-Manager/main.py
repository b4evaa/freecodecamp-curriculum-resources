def add_setting(settings,setting_pair):
    key,value = setting_pair

    if key.lower() in settings:
        return f"Setting '{key.lower()}' already exists! Cannot add a new setting with this name."

    else:
        settings[key.lower()] = value.lower()
        return f"Setting '{key.lower()}' added with value '{value.lower()}' successfully!"
    

def update_setting(settings,setting_pair):
    if not setting_pair[0].lower() in settings:
        return f"Setting '{setting_pair[0].lower()}' does not exist! Cannot update a non-existing setting."
    else:
        settings[setting_pair[0].lower()] = setting_pair[1].lower()
        return f"Setting '{setting_pair[0].lower()}' updated to '{setting_pair[1].lower()}' successfully!"
 

def delete_setting (settings,key):
    key = key.lower()

    if key in settings.keys():
        settings.pop(key)
        return f"Setting '{key}' deleted successfully!"
    
    else:
        return "Setting not found!"

def view_settings(test_settings):
    if not test_settings:
        return "No settings available."
    else:
        line = "Current User Settings:\n"
        for key,value in test_settings.items():
            line += f"{key.capitalize()}: {value.lower()}\n"
        return line

test_settings = {
  "theme":"Dark",
  "Notifications":"Enabled",
  "Volume" : "High"
}

print(view_settings(test_settings)) 

#Expected output:
#Current User Settings:
#Theme: dark
#Notifications: enabled
#Volume: high
