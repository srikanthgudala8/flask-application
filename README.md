# Basic Flask app

A small Flask app for practising Python deployment on an EC2 server.

| Route | Returns |
| --- | --- |
| `/` | HTML page showing the server's hostname |
| `/health` | `{"status": "ok"}` |
| `/api/hello/<name>` | JSON greeting |

## 1. Install Python and Git

Ubuntu:

```bash
sudo apt update && sudo apt install -y python3 python3-venv git
```

Amazon Linux 2023:

```bash
sudo dnf install -y python3 python3-pip git
```

## 2. Install the app

```bash
git clone https://github.com/srikanthgudala8/flask-application.git
cd flask-application
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 3. Run it

```bash
python app.py
```

Test it from a second terminal on the server:

```bash
curl http://localhost:5000/health
```

## 4. Open it in a browser

In the EC2 security group, add an inbound rule: Custom TCP, port 5000,
source "My IP". Then open `http://<EC2-PUBLIC-IP>:5000` (http, not https).

## Run with Gunicorn

`python app.py` uses Flask's development server. Gunicorn is the better
choice for anything beyond practice:

```bash
gunicorn --bind 0.0.0.0:5000 app:app
```

Press `Ctrl+C` to stop either one.
