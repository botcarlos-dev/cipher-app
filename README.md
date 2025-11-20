# Cipher Application

A Python GUI application that implements classical and modern ciphers:

- **Classical Ciphers:** Vigenère, Playfair  
- **Modern Ciphers:** DES,  AES (128/192/256 bits)

The application allows you to select a cipher, choose input files (message, key, and table for classical ciphers), select AES key size, and encrypt or decrypt files.

---

## Getting Started

Follow these instructions to run the application locally.

### 1. Clone the repository

```bash
git clone https://github.com/botcarlos-dev/cipher-app.git
cd cipher-app
```
### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  #Linux/macOS
# venv\Scripts\activate   #Windows
```
### 3. Install dependencies

```bash
pip install -r requirements.txt
```
### 4. Run the GUI

```bash
python3 -m src.gui.main_window
```
