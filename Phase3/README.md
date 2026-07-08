# Network Analysis: RTT Measurements with Wireshark

## Overview
This document analyzes Round-Trip Time (RTT) measurements from a Wireshark capture, breaking down the differences between Transport Layer RTT and Application Layer RTT.

---

## 1. Transport (TCP) RTT

The Transport RTT is calculated during the TCP three-way handshake, measuring pure network latency between client and server.

| **Metric** | **Details** |
|:---|:---|
| **Client IP** | `10.245.94.168` |
| **Server IP** | `34.223.124.45` |
| **Calculation** | `SYN-ACK Time` – `SYN Time` |
| **Result** | `8.140136000` – `7.790782200` = **349.35 ms** |

> **📌 Note:** This is the **base network RTT**. All subsequent TCP communication will be at least this fast.

---

## 2. Application (HTTP) RTT

The Application RTT measures the time from when the client sends the HTTP request to when it receives the first byte of the HTTP response. This includes both network latency and server processing time.

| **Metric** | **Details** |
|:---|:---|
| **Calculation** | `First Response Packet Time` – `HTTP GET Time` |
| **Result** | `8.449520500` – `8.140954400` = **308.57 ms** |

> **📌 Note:** The Application RTT includes:
> - Network RTT (Transport Layer)
> - Server Processing Time

---

## 3. Detailed Packet Analysis

| **Packet** | **Time** | **Source → Destination** | **Key Info** | **Analysis** |
|:---|:---|:---|:---|:---|
| **#38** | `7.790782200` | Client → Server | **TCP SYN** | Start of Transport RTT |
| **#39** | `8.140136000` | Server → Client | **TCP SYN-ACK** | **Transport RTT = 349.35 ms** |
| **#40** | `8.140751300` | Client → Server | **TCP ACK** | Handshake complete |
| **#41** | `8.140954400` | Client → Server | **HTTP GET** | Start of Application RTT |
| **#42** | `8.449512100` | Server → Client | **TCP ACK** | Transport ACK (not HTTP response) |
| **#43** | `8.449520500** | Server → Client | **TCP Packet (1 of 4)** | **First byte of HTTP response** |
| **#44-#45** | ... | Server → Client | **More TCP Packets** | Remaining response data |
| **#46** | `8.449534000` | Server → Client | **HTTP 200 OK** | Final reassembled response |

---

## 4. Key Observation

> **⚠️ Interesting Finding:** The **Application RTT (308.57 ms)** is actually **slightly *less* than** the **Transport RTT (349.35 ms)**.

### Why does this happen?

| **Factor** | **Explanation** |
|:---|:---|
| **Cold vs. Warm Routes** | Transport RTT includes initial routing delays; subsequent packets benefit from "warm" routes |
| **Client-Side Processing** | Initial SYN packet may experience client-side delays |
| **Network Stack Optimization** | Established connections often process faster |

> **💡 Takeaway:** Measuring RTTs separately provides different insights into network and server performance.

---

## 5. Troubleshooting: Delta Time > 2 Seconds

When you observe **delta times exceeding 2 seconds**, use this reference table to identify the likely culprit:

| **Symptom** | **Likely Culprit** | **Wireshark Filter** |
|:---|:---|:---|
| Gap occurs after TCP handshake but before HTTP response | **Server Processing** (slow app/database) | `http` or `tcp.analysis.ack_rtt` |
| Gap occurs during data transfer with retransmissions | **Network/Bandwidth** (packet loss, congestion) | `tcp.analysis.retransmission` |
| Gap occurs before the first SYN or after receiving data | **Client-Side** (DNS, app lag, user delay) | `dns` or `http.time` |
| Gap occurs with TCP ZeroWindow events | **Receiver Overwhelmed** (client or server) | `tcp.analysis.zero_window` |

### What is TCP ZeroWindow?

> **🔴 TCP ZeroWindow** means: *"My buffer is full. Stop sending data. I need time to process what I already have."*

**Filter**: `tcp.analysis.zero_window`

---

## 6. Summary

| **Layer** | **RTT Type** | **Time** | **Key Insight** |
|:---|:---|:---|:---|
| **Transport Layer** | TCP RTT | **349.35 ms** | Pure network latency |
| **Application Layer** | HTTP RTT | **308.57 ms** | Network + Server processing |

> **✅ Conclusion:** The application performed **40.78 ms faster** on an established connection, demonstrating the benefit of TCP connection reuse and optimized server processing.