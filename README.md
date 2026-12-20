# 🌐 Ekosistem — Offline Disaster Communication and Information Center

**Ekosistem** is a portable, offline local area network (LAN) server that brings together two vital needs when internet access is completely unavailable due to a disaster, crisis, or infrastructure outage: **local communication** and **access to reliable information**.

With no internet connection required, it provides instant messaging between devices connected to the same Wi-Fi network or local router. Using **Kiwix**, it also makes extensive, pre-downloaded information archives (such as Wikipedia, first-aid guides, and technical documentation) available to the entire network.

---

## ✨ Key Features

* **💬 Local Chat Without Internet:** Lets phones, tablets, and computers on the same local network communicate instantly through a web browser.
* **📚 Massive Offline Library (Kiwix):** Provides access to the full Wikipedia archive or custom `.zim` information packages without an internet connection.
* **⚡ Lightweight and Portable Architecture:** Runs from a single Python file (`ekosistem.py`) and can even be launched from a USB drive without a complicated installation.
* **🧠 Smart Memory Management:** Keeps chat history in memory, with a limit of the most recent 200 messages, without overloading the system.
* **🛡️ Clean Process Management:** Automatically and safely terminates the `kiwix-serve` process running in the background when the application closes.

---

## 📂 Project Structure

```text
Ekosistem/
├── ekosistem.py        # Main Flask server and Kiwix process manager
├── kutuphane.zim       # Offline information archive (e.g., Wikipedia)
├── kiwix-serve.exe     # Kiwix local content server (Windows)
├── mesajlar.json       # Chat data structure
├── LICENSE             # GNU GPL-3.0 license file
└── README.md           # Project documentation
```

---

## 🚀 Installation and Running

### 1. Requirements
* **Python 3.8** or later
* **Flask** library
* The `kiwix-serve` executable for your operating system and a `.zim` archive (`kutuphane.zim`)

### 2. Install Dependencies
Open a terminal or command prompt in the project directory and install Flask:
```bash
pip install flask
```

### 3. Start the System
```bash
python ekosistem.py
```

---

## 📱 Connecting from Other Devices on the Network

When the application starts, it launches two local services:

1. **Access from the Host Computer:**
   * **Chat Interface:** `http://localhost:5000`
   * **Offline Library:** `http://localhost:8080`

2. **Access from Other Phones and Computers:**
   * Find the server computer's local IP address (on Windows, use `ipconfig`; on Linux/macOS, use `ip a` or `ifconfig` and look for an address in the `192.168.x.x` format).
   * On devices connected to the same network, enter these addresses in a browser:
     * **For Chat:** `http://<SUNUCU_IP_ADRESI>:5000`
     * **For the Library:** `http://<SUNUCU_IP_ADRESI>:8080`

---

## 🔒 Security and Usage Notes

* **Use on Trusted Networks:** The server listens on the `0.0.0.0` interface so all devices on the local network can access it. Since it has no encryption or user authentication, run it only on local networks you trust.
* **Firewall:** If other devices cannot connect, allow local network (Private Network) access to ports **5000** and **8080** through the server computer's firewall. Never expose these ports to the public internet using port forwarding.
* **Data Privacy:** Messages are not permanently stored on disk; chat history is cleared when the server restarts.

---

## 🤝 Contributing

This is an open-source project, and everyone interested in contributing to disaster preparedness technology is welcome. Open an **Issue** to report a bug or submit a **Pull Request** with your improvements.

## 📄 License

This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)**. See the `LICENSE` file for details.
