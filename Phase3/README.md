# HTTP Traffic Analysis with Wireshark

## Part 1 – HTTP Response from Server

After the client sends the HTTP GET request, the server responds with:

**Status:** `HTTP/1.1 200 OK`

![HTTP Response](image.png)

This indicates that:

- The request was successfully received.
- The server processed the request correctly.
- The requested resource was returned to the client.

---

# Part 2 – HTTP Status Code

The captured response contains the following status code:

| **Field** | **Value** |
|-----------|-----------|
| **HTTP Version** | HTTP/1.1 |
| **Status Code** | **200 OK** |
| **Meaning** | The request was successful and the server returned the requested resource. |

![HTTP Status Code](image-1.png)

---

# Part 3 – RTT (Round Trip Time) Analysis

## Application Layer RTT

Application RTT measures the time between sending an **HTTP GET** request and receiving the **first byte of the HTTP response**.

It includes:

- Network delay (TCP RTT)
- Server processing time

**Formula**

```text
Application RTT = Transport RTT + Server Processing Time
```

### Calculation

| **Packet** | **Time (s)** |
|------------|-------------:|
| HTTP GET (#41) | 8.140954400 |
| First HTTP Response (#43) | 8.449520500 |

```text
Application RTT
= 8.449520500 − 8.140954400
= 0.3085661 s
≈ 308.57 ms
```

The time difference is approximately **308.57 ms**.

![Application RTT](image-2.png)

---

## Transport Layer RTT (TCP RTT)

Transport RTT is calculated during the **TCP Three-Way Handshake**.

It measures only the network latency between the client and the server.

### Calculation

| **Packet** | **Time (s)** |
|------------|-------------:|
| SYN (#38) | 7.790782200 |
| SYN-ACK (#39) | 8.140136000 |

```text
Transport RTT
= 8.140136000 − 7.790782200
= 0.3493538 s
≈ 349.35 ms
```

The Transport RTT is approximately **349.35 ms**.

![Transport RTT](image-3.png)

---

## RTT Summary

| **Metric** | **Calculation** | **Result** |
|------------|-----------------|-----------:|
| **Transport (TCP) RTT** | SYN → SYN-ACK | **349.35 ms** |
| **Application (HTTP) RTT** | HTTP GET → First HTTP Response | **308.57 ms** |

---

## Packet-by-Packet Analysis

| **Packet** | **Time (s)** | **Source → Destination** | **Description** |
|------------|-------------:|--------------------------|-----------------|
| **#38** | 7.790782200 | Client → Server | TCP **SYN** (Start of TCP handshake) |
| **#39** | 8.140136000 | Server → Client | TCP **SYN-ACK** (Transport RTT ends) |
| **#40** | 8.140751300 | Client → Server | TCP **ACK** (TCP connection established) |
| **#41** | 8.140954400 | Client → Server | **HTTP GET** request |
| **#42** | 8.449512100 | Server → Client | TCP ACK acknowledging the GET request |
| **#43** | 8.449520500 | Server → Client | First TCP segment containing the HTTP response |
| **#44** | — | Server → Client | Additional HTTP response data |
| **#45** | — | Server → Client | Additional HTTP response data |
| **#46** | 8.449534000 | Server → Client | Reassembled **HTTP/1.1 200 OK** response |

---

## Observation

Interestingly, the measured **Application RTT (308.57 ms)** is slightly smaller than the **Transport RTT (349.35 ms)**.

This can occur because:

- The TCP handshake measures the initial network connection setup.
- After the connection is established, packets may follow an optimized path.
- The operating system and network stack can process subsequent packets more efficiently.

Therefore, **Transport RTT** and **Application RTT** do not always have to be identical.

---

# Part 4 – Diagnosing Large Delays (> 2 Seconds)

If the **Time Delta** between packets is greater than **2 seconds**, the delay may originate from different components.

## Common Causes

| **Observed Symptom** | **Likely Cause** |
|----------------------|------------------|
| Delay occurs after TCP handshake but before HTTP response | **Server processing** (slow application or database) |
| Delay occurs during data transfer with retransmissions | **Network congestion**, bandwidth limitation, or packet loss |
| Delay occurs before the SYN packet or before sending the request | **Client-side delay** (application, DNS lookup, or user action) |
| TCP ZeroWindow packets appear | Receiver cannot process incoming data fast enough |

---

## How to Identify the Problem in Wireshark

| **Wireshark Feature** | **What to Look For** | **Possible Cause** |
|-----------------------|----------------------|--------------------|
| **Time Delta** | Large gaps between packets | General communication delay |
| **TCP Retransmission** | Multiple retransmitted packets | Packet loss or network congestion |
| **TCP Duplicate ACK** | Repeated ACKs | Lost packets |
| **TCP ZeroWindow** | Receiver advertises a zero window | Client or server processing bottleneck |
| **HTTP Request → Response Gap** | Long delay before first response | Slow server processing |
| **DNS Query Delay** | Long DNS resolution time | DNS server or client issue |

---

## TCP ZeroWindow

**TCP ZeroWindow** means that the receiver's buffer is full and it cannot accept more data temporarily.

In simple terms:

> "My receive buffer is full. Please stop sending data until I finish processing the existing data."

This usually indicates:

- High CPU usage
- Slow disk operations
- Slow application processing
- Insufficient receive buffer space

---

# Conclusion

| **Metric** | **Value** |
|------------|----------:|
| **HTTP Status** | **200 OK** |
| **Transport RTT** | **349.35 ms** |
| **Application RTT** | **308.57 ms** |
| **TCP Handshake** | Successful |
| **HTTP Request** | Successful |
| **HTTP Response** | Successfully received |