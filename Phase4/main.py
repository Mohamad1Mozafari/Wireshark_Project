import os
import sys
import pyshark


# -------------------------------------------------------
# Read capture file
# -------------------------------------------------------
capture_file = os.path.abspath("wire_shark_out.pcapng")

if len(sys.argv) > 1:
    capture_file = sys.argv[1]

capture = pyshark.FileCapture(capture_file, keep_packets=True)


# -------------------------------------------------------
# Show TCP Payload (your first code)
# -------------------------------------------------------
def show_inside_http_packets(capture):
    print("\n================ TCP / HTTP Payload ================\n")

    for packet in capture:
        try:
            if hasattr(packet, "tcp") and hasattr(packet.tcp, "payload"):

                payload = packet.tcp.payload
                print(f"Packet #{packet.number}")
                # print("TCP Payload (HEX):")
                # print(payload)

                hex_split = payload.split(":")
                human_readable = ""

                for h in hex_split:
                    try:
                        human_readable += chr(int(h, 16))
                    except:
                        human_readable += "."

                print("Decoded Payload:")
                print(human_readable)
                print("-" * 60)

        except AttributeError:
            pass


# -------------------------------------------------------
# Find all packets for same IP / Port
# -------------------------------------------------------
def show_connections(capture):

    print("\n================ Connections ==================\n")

    destination_ip = None
    destination_port = None

    for packet in capture:

        try:
            if hasattr(packet, "http") and hasattr(packet.http, "request_method"):

                destination_ip = packet.ip.dst
                destination_port = packet.tcp.dstport
                break

        except:
            continue

    if destination_ip is None:
        print("No HTTP GET packet found.")
        return

    print("Destination IP :", destination_ip)
    print("Destination Port :", destination_port)

    print("\nPackets using same destination IP:\n")

    for packet in capture:
        try:
            if packet.ip.dst == destination_ip:
                print(
                    f"Packet {packet.number} : "
                    f"{packet.ip.src} -> {packet.ip.dst}"
                )
        except:
            pass

    print("\nPackets using same IP but different destination port:\n")

    for packet in capture:
        try:
            if (
                packet.ip.dst == destination_ip
                and packet.tcp.dstport != destination_port
            ):
                print(
                    f"Packet {packet.number} : "
                    f"Port {packet.tcp.dstport}"
                )
        except:
            pass
    return destination_ip , destination_port

# -------------------------------------------------------
# Application RTT
# -------------------------------------------------------
def app_RTT(capture ):

    request_time = None

    for packet in capture:

        try:

            if hasattr(packet.http, "request_method"):
                request_time = float(packet.sniff_timestamp)

            elif (
                request_time is not None
                and hasattr(packet.http, "response_code")
            ):

                response_time = float(packet.sniff_timestamp)

                rtt = response_time - request_time

                print("\nApplication RTT")
                print("----------------")
                print(f"{rtt:.6f} seconds")

                return rtt

        except:
            pass


# -------------------------------------------------------
# Transport RTT (TCP Handshake)
# -------------------------------------------------------
def transport_delay(capture , destination_ip , destination_port):

    syn_time = None

    for packet in capture:
        if not ((packet.ip.src == destination_ip or packet.ip.dst == destination_ip)
                    and
                    (packet.tcp.srcport == destination_port or
                    packet.tcp.dstport == destination_port)
                ):
            continue
        try:

            flags = packet.tcp.flags

            # SYN
            if flags == "0x0002":
                syn_time = float(packet.sniff_timestamp)

            # SYN ACK
            elif flags == "0x0012" and syn_time is not None:

                synack_time = float(packet.sniff_timestamp)

                rtt = synack_time - syn_time

                print("\nTransport RTT")
                print("----------------")
                print(f"{rtt:.6f} seconds")

                return rtt

        except:
            pass


# -------------------------------------------------------
# HTTP Summary
# -------------------------------------------------------
def print_http_summary(capture):

    print("\n================ HTTP Summary ==================\n")

    for packet in capture:

        try:

            print(f"\nPacket #{packet.number}")
            print("--------------------------------")

            print("Source IP      :", packet.ip.src)
            print("Destination IP :", packet.ip.dst)

            print("Source Port    :", packet.tcp.srcport)
            print("Destination Port :", packet.tcp.dstport)
            if hasattr(packet.http, "request_method"):

                print("Type           : HTTP Request")
                print("Method         :", packet.http.request_method)

                if hasattr(packet.http, "host"):
                    print("Host           :", packet.http.host)

                if hasattr(packet.http, "request_uri"):
                    print("URI            :", packet.http.request_uri)

                if hasattr(packet.http, "user_agent"):
                    print("User-Agent     :", packet.http.user_agent)

            elif hasattr(packet.http, "response_code"):

                print("Type           : HTTP Response")
                print("Status Code    :", packet.http.response_code)

                if hasattr(packet.http, "response_phrase"):
                    print("Status         :", packet.http.response_phrase)

        except:
            pass


# -------------------------------------------------------
# Main
# -------------------------------------------------------

capture = pyshark.FileCapture(capture_file, keep_packets=True)
packets = list(capture)
capture.close()

show_inside_http_packets(packets)
destination_ip , destination_port  =show_connections(packets)
app_RTT(packets)
transport_delay(packets , destination_ip , destination_port )
print_http_summary(packets)