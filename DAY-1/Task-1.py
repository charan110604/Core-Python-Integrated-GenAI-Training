# Task - 1: Select app based on port number
port = int(input("Enter the port number: "))

if(port >= 5001 and port <= 5099):
    app = "CRM"
else:
    app="demoApp"

print(f'App selected: {app} and port: {port}')

# Task - 2
login = input("Enter your login: ")
if login == "root" or login == "admin":
    port =int(
        input("Enter the port number: ")
    )
    if port >= 5001 and port <= 5099:
        app = "CRM"
    else:
        app="demoApp"
    print(f'App selected: {app} and port: {port}')
else:
    print("Access denied you are not admin.")

# Task - 3 

shell_name = input("Enter the shell name: ")
if shell_name == "bash":
    profile_name = input("Enter the configuration file for bash: ")
    print(f'Shell selected: {shell_name} and configuration file: {profile_name}')
elif shell_name == "ksh":
    profile_name = input("Enter the configuration file for ksh: ")
    print(f'Shell selected: {shell_name} and configuration file: {profile_name}')
elif shell_name == "csh":
    profile_name = input("Enter the configuration file for csh: ")
    print(f'Shell selected: {shell_name} and configuration file: {profile_name}')
else:
    print("default shell name is /bin/nologin and configuration file is /etc/profile")
