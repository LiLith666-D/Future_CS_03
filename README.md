# Secure File Sharing System Using AES Encryption

## Overview

This project implements a **Secure File Sharing System** using a Python-based backend and a web-based frontend. The primary objective is to ensure that files uploaded to the system are protected using **Advanced Encryption Standard (AES)** and are never stored in plaintext on the server.

The application demonstrates secure file handling by encrypting files before storage and decrypting them only at the time of download, simulating real-world secure data sharing environments.

---

## Objectives

- Implement secure file upload and download functionality
- Apply cryptographic techniques for data protection
- Encrypt files at rest using AES
- Prevent unauthorized access to stored files
- Demonstrate frontend and backend integration
- Follow secure coding and storage best practices

---

## Features

- Secure file upload through a web interface
- AES-based encryption for all uploaded files
- Encrypted file storage on the server
- Secure file download with on-the-fly decryption
- Support for multiple file uploads
- Clean and user-friendly frontend
- REST-based backend implementation

---

## Technologies Used

- Python 3
- Flask Framework
- PyCryptodome (AES Encryption)
- HTML, CSS, JavaScript
- Kali Linux
- Git and GitHub

---

## Cryptography Implementation

- Encryption Algorithm: Advanced Encryption Standard (AES)
- Key Size: 256-bit
- Mode of Operation: Cipher Block Chaining (CBC)
- Initialization Vector: Randomly generated per file
- Padding Scheme: PKCS7

Each file is encrypted before storage and decrypted only during download, ensuring data confidentiality at rest.

---

## How to Execute

### 1. Create Virtual Environment

````python3 -m venv venv````
````source venv/bin/activate ````

### 2. Install Dependencies

````pip install -r requirements.txt````

### 3. Run the Backend Server

````python app.py````

The backend server will start on `http://127.0.0.1:5000`.

### 4. Run the Frontend

Open the frontend file in a web browser:


````frontend/index.html````

---

## Application Workflow

1. User selects files using the web interface
2. Files are sent to the backend via HTTP requests
3. Backend encrypts files using AES before storage
4. Encrypted files are stored securely on the server
5. When requested, files are decrypted and sent to the user
6. Plaintext files are never stored on disk

---

## Testing Performed

* Verified encryption of files before storage
* Confirmed encrypted files are unreadable at rest
* Validated successful decryption during download
* Tested multiple file upload functionality
* Verified frontend-backend communication

---

## Learning Outcomes

* Practical understanding of file encryption using AES
* Hands-on experience with secure file handling
* Understanding of encryption at rest
* Knowledge of frontend and backend integration
* Improved understanding of cryptography and cybersecurity concepts

---

## Security Note

This project is intended for educational and demonstration purposes. For production deployment, additional security measures such as authentication, HTTPS, access control, and key rotation should be implemented.

---

## Conclusion

This project demonstrates the successful implementation of a secure file sharing system using AES encryption. By encrypting files before storage and decrypting them only during download, the system ensures strong data protection and follows secure storage best practices. The project provides a solid foundation for advanced secure storage and data protection solutions.

---

## Author

Dheekshita R

---

