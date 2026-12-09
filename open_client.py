from scapy.all import *
import ipaddress

while True:
    SERVER_IP = input("enter IP address: ")
    try:
        ipaddress.ip_address(SERVER_IP)
        break
    except ValueError:
        print("invalid IP address, try again")

ans = sr1(IP(dst=SERVER_IP)/ICMP(), timeout=2, verbose=0)
if ans == None:
    print("host is not responding")
else:
    for port in range(20, 1025):
        packet = IP(dst=SERVER_IP) / TCP(dport=port, flags="S")
        ans = sr1(packet, timeout=1, verbose=0)
        if ans != None and TCP in ans:
            if ans[TCP].flags == "SA":
                print("port", port, "is open")