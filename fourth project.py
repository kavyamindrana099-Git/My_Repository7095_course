from netmiko import ConnectHandler
Cisco_Device = {
    "device_type" : "cisco_ios",
    "host" : "192.168.31.52",
    "username" : "cisco",
    "password" : "123456789",
    "secret" : "cisco123"
}
connection = ConnectHandler(**Cisco_Device)
connection.enable()
show_commands = ["show ip route","show interface desc","show clock"]
for command in show_commands:
    print(f"\n {command}\n")
    output = connection.send_command(command)
    print(output)
connection.disconnect()