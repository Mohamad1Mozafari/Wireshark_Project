# HTTP Traffic Analyzer using PyShark

## Overview

This project analyzes an HTTP packet capture (`.pcapng`) using **PyShark**. It extracts useful information from captured network traffic, including:

- TCP payload contents
- HTTP requests and responses
- Network connections
- Application-layer Round Trip Time (HTTP RTT)
- Transport-layer Round Trip Time (TCP Handshake RTT)

The program is designed for learning computer networks and understanding the relationship between TCP and HTTP.

---

## Features

### 1. TCP Payload Extraction

The program scans every TCP packet that contains payload data.

It:

- Reads the payload in hexadecimal format.
- Converts hexadecimal bytes into readable ASCII characters.
- Displays the decoded content.

Example output:

```
Packet #12

Decoded Payload:
GET /index.html HTTP/1.1
Host: example.com
User-Agent: curl/8.5.0
```

---

### 2. Connection Analysis

The program finds the first HTTP request and extracts:

- Destination IP
- Destination Port

Then it prints:

- Every packet sent to the same destination IP.
- Packets sent to the same IP but using different destination ports.

This helps identify all communication associated with a server.

---

### 3. Application RTT (HTTP)

The application-level RTT is calculated as:

```
HTTP Response Time
      -
HTTP Request Time
```

The program:

1. Finds the first HTTP request.
2. Stores its timestamp.
3. Finds the matching HTTP response.
4. Computes

```
RTT = Response Time - Request Time
```

Example:

```
Application RTT
---------------
0.004932 seconds
```

---

### 4. Transport RTT (TCP Handshake)

The transport RTT is measured using the TCP three-way handshake.

The program locates:

- SYN packet
- SYN-ACK packet

Then computes

```
RTT = SYN-ACK Time - SYN Time
```

Example:

```
Transport RTT
-------------
0.001327 seconds
```

---

### 5. HTTP Summary

For every HTTP packet, the program prints a summary.

For requests:

- Source IP
- Destination IP
- Source Port
- Destination Port
- HTTP Method
- Host
- URI
- User-Agent

Example:

```
Packet #5

Source IP      : 192.168.1.5
Destination IP : 93.184.216.34

Method         : GET
Host           : example.com
URI            : /
User-Agent     : curl/8.5.0
```

For responses:

- Source IP
- Destination IP
- Status Code
- Status Message

Example:

```
Packet #6

Status Code : 200
Status      : OK
```

---

## Requirements

- Python 3.x
- PyShark
- Wireshark (TShark must be installed)

Install PyShark:

```bash
pip install pyshark
```

---

## Project Structure

```
.
├── analyzer.py
├── wire_shark_out.pcapng
└── README.md
```

---

## Usage

Analyze the default capture:

```bash
python analyzer.py
```

Analyze another capture:

```bash
python analyzer.py capture_file.pcapng
```

---

## Program Workflow

```
Read PCAP File
       │
       ▼
Extract TCP Payload
       │
       ▼
Find HTTP Connection
       │
       ▼
Compute HTTP RTT
       │
       ▼
Compute TCP RTT
       │
       ▼
Print HTTP Summary
```

---

## Example Output

```
================ TCP / HTTP Payload ================

Packet #7
Decoded Payload:
GET / HTTP/1.1
Host: example.com

----------------------------------------------------

Destination IP : 93.184.216.34
Destination Port : 80

Application RTT
---------------
0.003864 seconds

Transport RTT
-------------
0.001214 seconds

Packet #7
--------------------------------
Source IP      : 192.168.1.10
Destination IP : 93.184.216.34

Method         : GET
Host           : example.com
URI            : /
```

---

## Concepts Demonstrated

This project demonstrates several networking concepts:

- TCP packet inspection
- TCP payload decoding
- HTTP request analysis
- HTTP response analysis
- Connection identification
- TCP three-way handshake
- Transport-layer latency measurement
- Application-layer latency measurement
- Packet capture analysis using PyShark

---

## Notes

- The program analyzes the **first HTTP request/response pair** for RTT calculation.
- Transport RTT is calculated from the first observed TCP handshake matching the destination IP and port.
- The capture file must contain HTTP traffic (not HTTPS) to decode application-layer data directly.

---

## Author

Developed as a Computer Networks packet analysis project using Python and PyShark.