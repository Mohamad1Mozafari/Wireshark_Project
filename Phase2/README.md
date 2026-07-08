# Part 1 – HTTP Packets

To display only **HTTP** packets in Wireshark, use the following display filter:

```text
tcp.port == 80
```

This filter shows all traffic using **TCP port 80 (HTTP)**.

The captured HTTP packets are shown below.

![HTTP Packets](image.png)

---

The client sends an **HTTP GET** request to the server to retrieve the HTML page.

![HTTP GET Request](image-1.png)

The packet details contain the HTTP request headers and request information.

![HTTP GET Details](image-2.png)

The server successfully responds with an **HTTP/1.1 200 OK** message, indicating that the requested resource was found and returned.

![HTTP 200 OK Response](image-3.png)

---

# Part 2 – Application Layer (Layer 7)

The first HTTP packet is the **GET** request sent by the client.

The Application layer contains the HTTP protocol information, including request headers.

![Application Layer](image-4.png)

The packet details include the following important fields:

| **Field** | **Value** |
|-----------|-----------|
| **Host** | `neverssl.com` |
| **HTTP Version** | `HTTP/1.1` |
| **User-Agent** | `curl/8.18.0` |
| **Method** | `GET` |

![HTTP Header Details](image-5.png)

### Explanation

- **Host** specifies the destination website.
- **HTTP Version** indicates the HTTP protocol used.
- **User-Agent** identifies the client application sending the request.
- **GET** requests the specified resource from the server.

---

# Part 3 – Transport Layer (Layer 4)

The Transport layer uses the **TCP** protocol to provide reliable communication.

The TCP header contains the source and destination port numbers.

![Transport Layer](image-6.png)

The packet details show:

| **Field** | **Description** |
|-----------|-----------------|
| **Protocol** | TCP |
| **Source Port** | Client's temporary (ephemeral) port |
| **Destination Port** | **80 (HTTP)** |

![TCP Ports](image-7.png)

The source port is dynamically assigned by the operating system, while the destination port **80** identifies the HTTP service running on the server.

---

# Part 4 – Network Layer (Layer 3)

The Network layer is responsible for delivering packets between hosts using **IP** addresses.

The IP header contains the source and destination IP addresses.

![Network Layer](image-8.png)

The packet details show:

| **Field** | **Description** |
|-----------|-----------------|
| **Source IP** | Client IP address |
| **Destination IP** | Server IP address |
| **Protocol** | IPv4 |

![IP Addresses](image-9.png)

The **Source IP** identifies the client that initiated the request, while the **Destination IP** identifies the web server hosting the requested resource.