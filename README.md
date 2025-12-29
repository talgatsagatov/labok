# LAB 1 --- Remote Procedure Call (RPC) Implementation

**Course:** Distributed Computing\
**Lab:** RPC Implementation & Deployment on AWS EC2\
**Language:** Python\
**Protocol:** TCP sockets with JSON serialization

------------------------------------------------------------------------

## Overview

This project implements a simple **Remote Procedure Call (RPC)** system
using Python. The system consists of a **client** and a **server**
running on **two separate AWS EC2 instances**.

The client sends a request to the server to execute a remote function.
The server processes the request and sends the result back to the
client.

The implementation demonstrates: - Basic RPC mechanism - Client--server
communication over the network - Timeout and retry logic - Failure
handling - At-least-once RPC semantics

------------------------------------------------------------------------

## Architecture

-   **Server Node (EC2)**
    -   Listens on TCP port `5000`
    -   Exposes remote methods:
        -   `add(a, b)`
        -   `get_time()`
        -   `reverse_string(s)`
    -   Parses JSON requests and sends JSON responses
-   **Client Node (EC2)**
    -   Sends RPC requests to the server
    -   Uses timeout and retry logic
    -   Prints the final result or error

------------------------------------------------------------------------

## Project Structure

. ├── server.py ├── client.py └── README.md

------------------------------------------------------------------------

## Requirements

-   Python 3.8+
-   AWS EC2 (Ubuntu 22.04 recommended)
-   Open TCP port `5000` in Security Group

------------------------------------------------------------------------

## How to Run

### Start the Server

``` bash
python3 server.py
```

### Run the Client

Edit `client.py` and set the server IP, then run:

``` bash
python3 client.py
```

------------------------------------------------------------------------

## Failure Demonstration

Uncomment the artificial delay in `server.py`:

``` python
time.sleep(5)
```

The client will timeout and retry the request.

------------------------------------------------------------------------

## RPC Semantics

This system provides **at-least-once RPC semantics** because the client
retries requests on timeout.

------------------------------------------------------------------------

## Submission

-   Video demo (1--2 minutes)
-   Source code repository with this README

------------------------------------------------------------------------

## Conclusion

This lab demonstrates basic RPC principles and failure handling in a
distributed system deployed on AWS EC2.
