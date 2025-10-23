from netmiko import ConnectHandler

Cisco_Device = {
    "device_type" : "cisco_ios",
    "host" : "sandbox-iosxr-1.cisco.com",
    "username" : "admin",
    "password" : "C1sco12345"   
}

connection = ConnectHandler(**Cisco_Device)
prompt = connection.find_prompt()
print(prompt)
# output = connection.send_command("show run")
# print(output)
connection.disconnect()