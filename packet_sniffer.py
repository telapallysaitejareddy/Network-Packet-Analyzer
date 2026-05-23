from scapy.all import *

# Function to process packets
def packet_callback(packet):

    print("\n==============================")

    # Check if packet has IP layer
    if packet.haslayer(IP):

        print(f"Source IP: {packet[IP].src}")
        print(f"Destination IP: {packet[IP].dst}")
        print(f"Protocol: {packet[IP].proto}")

    # Display payload data if available
    if packet.haslayer(Raw):
        print(f"Payload Data: {packet[Raw].load}")

# Start sniffing packets
print("Starting Packet Sniffer...")

sniff(prn=packet_callback, store=False)