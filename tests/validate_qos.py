import os

print("Checking flows...\n")
os.system("ovs-ofctl -O OpenFlow13 dump-flows s1")
