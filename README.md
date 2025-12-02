# Implement TUS protocol with Python

<br>

---

<br>

## What is TUS ?

The TUS protocol is an open, HTTP-based protocol for resumable file uploads, meaning an upload can be paused and resumed without restarting from the beginning. It is designed to be simple, extensible, and platform-independent, making it useful for handling large files or unreliable network connections. Key operations include using a HEAD request to check the current upload progress (offset) and a PATCH request to upload new data. 

<br>

## How it works

* Resumable uploads: If a connection is interrupted, a user can pause, or a server goes down, the client can resume the upload from where it left off.



* Core operations:
  * `HEAD` request: The client sends a HEAD request to the upload's URL to ask the server how many bytes have already been received. The server responds with this offset.
  * `PATCH` request: The client sends a PATCH request to the same URL, including the new data and a Content-Range header that indicates which bytes are being sent.
  

* Extensible: The protocol has a small core but is designed to be extended with additional features like termination or creation protocols, allowing for a wide range of implementations.


* Open and cross-platform: It is open-source, and its design allows it to be implemented in any programming language or on any platform. 

<br>

## Benefits of using TUS

* Reliability: It prevents the loss of previously uploaded data due to network issues or accidental interruptions.


* User experience: It allows users to pause uploads and resume them later, and provides a progress bar to show the current status.


* Efficiency: It avoids the need to re-upload the entire file when an interruption occurs. 

<br>
<br>

## Core API

<br>

```
POST   /files           → create upload task, received a URL
HEAD   /files/{id}      → query upload progress (for resumable)
PATCH  /files/{id}      → upload data (with offset)
DELETE /files/{id}      → cancel upload
```

<br>

## Demo Assume

<br>

We assume we have a single backend server, store upload_id with in-memory, and we using Django for backend framework


<br>

## FLow Chart

```
┌─────────────────────────────────────────────────────────────────┐
│                         Frontend (Uppy)                         │
└─────────────────────────────────────────────────────────────────┘
     │                           │                        │
     │ 1. POST /upload/          │                        │
     │    Headers:               │                        │
     │    - Upload-Length: 2GB   │                        │
     │    - Upload-Metadata      │                        │
     ▼                           │                        │
┌─────────────┐                  │                        │
│ Create Task │ ◄── Return Location: /upload/{id}         │
└─────────────┘                  │                        │
                                 │ 2. PATCH /upload/{id}  │
                                 │    Headers:            │
                                 │    - Upload-Offset: 0  │
                                 │    Body: [5MB chunk]   │
                                 ▼                        │
                         ┌───────────────┐                │
                         │ Write chunk   │                │
                         │ Update offset │                │
                         └───────────────┘                │
                                 │                        │ (Repeat N times)
                                 ▼                        │
                        Return Upload-Offset: 5MB ────────┘
                                 │
                                 ▼
                    ┌──────────────────────┐
                    │ offset == file_size  │
                    │ → move to final dir  │
                    │ → All completed      │
                    └──────────────────────┘
```

<br>
<br>

## Start

```
python manage.py makemigrations upload_app

python manage.py migrate

python manage.py runserver 0.0.0.0:8000 
```
     