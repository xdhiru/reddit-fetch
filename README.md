# **How to Use**

Two ways to run the bot: **Docker** (preferred) or **Bare Metal**.

## **Method 1: Docker (Preferred)**

### 1. **Edit `.env`**

Add your credentials to `.env`.

### 2. **Build Docker images**

```bash
docker compose build
```

### 3. **Start services**

```bash
docker compose up -d
```

### 4. **Run bot inside container**

```bash
docker exec -it reddit-fetch python3 bot.py
```

---

## **Method 2: Bare Metal**

### 1. **Edit `.env`**

Add your credentials to `.env`.

### 2. **Create virtual environment**

```bash
python -m venv venv
```

### 3. **Activate virtual environment**

* **Windows**:

  ```bash
  venv\Scripts\activate
  ```
* **Linux/macOS**:

  ```bash
  source venv/bin/activate
  ```

### 4. **Install dependencies**

```bash
pip install -r requirements.txt
```

### 5. **Run bot**

```bash
python3 bot.py
```