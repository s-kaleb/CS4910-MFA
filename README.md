# CS4910-MFA
Passwordless Multi-Factor Authentication on Django

## Setup

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Create a virtual environment

```bash
python -m venv mfa_venv
```

### 3. Activate the virtual environment

**Windows (PowerShell):**

```powershell
.\mfa_venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
mfa_venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create a user

```bash
python manage.py createsuperuser
```

Follow the prompts to create a username, email, and password.

## Running the Application

Start the Django development server:

```bash
python manage.py runserver
```

The application will be available at:

http://127.0.0.1:8000/

