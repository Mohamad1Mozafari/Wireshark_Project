# Website Selection

Initially, the following website was tested:

```text
http://ww19.bobmovies.us
```

However, the request returned an error and was not suitable for the experiment.

![Website Error](image.png)

The website itself is reachable in a web browser:

![Website](image-1.png)

For the remainder of this experiment, **http://neverssl.com** was used because it supports plain HTTP and is commonly used for networking demonstrations.

![NeverSSL Website](image-2.png)

---

# Part 1 – Using `curl`

## Retrieve the HTML Source

Run the following command:

```bash
curl http://neverssl.com
```

The command downloads the HTML content of the webpage and prints it directly to the terminal.

![curl Output](image-3.png)

---

## Public IP Address

The public IP address is the Internet-facing address assigned by the ISP. It is visible to external servers when connecting to websites.

![Public IP](image-4.png)

---

## Private IP Address (WSL)

Since the experiment was performed inside **Windows Subsystem for Linux (WSL)**, the Linux environment has its own private IP address.

![WSL Private IP](image-5.png)

---

## Windows Network Configuration

The Windows network configuration can be viewed using:

```cmd
ipconfig /all
```

This command displays detailed information about all network adapters, including:

- IPv4 address
- IPv6 address
- Subnet mask
- Default gateway
- DNS servers
- MAC address

![ipconfig Output 1](image-6.png)

![ipconfig Output 2](image-7.png)

---

The network interfaces detected by the operating system are shown below.

![Network Interfaces](image-8.png)

---

# Part 2 – Display HTTP Headers

Run the following command:

```bash
curl -I http://neverssl.com
```

The `-I` option sends an **HTTP HEAD** request and retrieves **only the HTTP response headers**, without downloading the webpage content.

This is useful for viewing information such as:

- HTTP status code
- Server software
- Content-Type
- Content-Length
- Date
- Cache-Control
- Location (redirects)

![HTTP Headers](image-9.png)

---

# Part 3 – Follow Redirects

Run the following command:

```bash
curl -L http://neverssl.com
```

The `-L` option tells **curl** to automatically follow HTTP redirects (3xx responses) until the final destination is reached.

For **neverssl.com**, the output is almost identical to:

```bash
curl http://neverssl.com
```

because the website does **not** redirect the client to another URL.

![curl -L Output](image-10.png)

---

## Difference Between `curl` and `curl -L`

| **Command** | **Behavior** |
|--------------|--------------|
| `curl URL` | Downloads the requested resource but stops if the server responds with a redirect. |
| `curl -L URL` | Automatically follows one or more redirects and downloads the final resource. |

### Example

If a website redirects:

```text
http://example.com
        ↓
HTTP 301 Moved Permanently
        ↓
https://example.com
```

- `curl http://example.com` shows only the redirect response.
- `curl -L http://example.com` follows the redirect automatically and retrieves the final webpage.

Since **neverssl.com** does not redirect HTTP requests, both commands produce essentially the same result.