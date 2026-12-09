\# Secure Login Lab



A Django authentication lab with authenticator-based MFA and failed-login rate limiting. The app runs in a Debian VM in VirtualBox. I used Burp Suite on Windows to inspect the browser traffic over a host-only network.



\## What I verified



| Test | Observed result |

|---|---|

| Sign in with the correct password | Burp captured `302 Found` with `Location: /accounts/2fa/authenticate/`. |

| Submit incorrect passwords repeatedly for the test account | The sign-in form displayed “Too many failed login attempts. Try again later.” The response status was `200 OK`. |

| Sign in with a valid authenticator code | The private dashboard opened. |



\## Dashboard



!\[Private dashboard after sign-in](evidence/03-private-dashboard.png)



\## Run the lab



From the project folder on Debian, make sure `python3-venv` is installed, then run:



```bash

python3 -m venv .venv

source .venv/bin/activate

python -m pip install -r requirements.txt

export DJANGO\_SECRET\_KEY="$(python -c 'from django.core.management.utils import get\_random\_secret\_key; print(get\_random\_secret\_key())')"

python manage.py migrate

```



In `config/settings.py`, set `ALLOWED\_HOSTS` to your VM’s host-only IP. Run `python manage.py runserver YOUR\_VM\_IP:8000` with that same IP. Open `/accounts/signup/` in your browser. The lab prints the email confirmation link in the Django terminal. After confirming the test account, open `/accounts/2fa/` to enroll an authenticator.

