# nc-vinyl

# Connecting the app to the backend:

Start the backend from the project root:
uvicorn app.main:app --host 0.0.0.0 --port 8000
Change app.main:app if your FastAPI file is in a different place.
Find your computer’s LAN IP:
macOS: ipconfig getifaddr en0 (or en1)
Windows: ipconfig, then look for the IPv4 address under Wi-Fi
Linux: hostname -I

Create a .env file in the Expo project and set the backend URL:
EXPO_PUBLIC_API_URL=http://<your-ip>:8000
Use 127.0.0.1 only for the iOS simulator on the same machine. Physical phones need your computer’s LAN IP.
Restart Expo with a clean cache:
npx expo start -c
Check the backend is reachable. On the phone, open a browser at http://<your-ip>:8000/docs. If the FastAPI docs load, the connection works.

Troubleshooting

Phone and computer must be on the same Wi-Fi network.
Windows: set the Wi-Fi network to Private, and allow Python through the firewall if prompted.
Linux: if ufw is active, allow the port with sudo ufw allow 8000/tcp.
Use --host 0.0.0.0, not 127.0.0.1, when starting uvicorn.
