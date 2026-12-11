import hashlib
import requests


def check_password_breach(password):
    # Create SHA-1 hash locally
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()

    # K-Anonymity:
    # Only first 5 characters of the hash are sent to the API
    prefix = sha1[:5]
    suffix = sha1[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(
            url,
            timeout=5,
            headers={
                "User-Agent": "Password-Security-Analyzer"
            }
        )

        if response.status_code != 200:
            return None

    except requests.RequestException:
        return None

    # Check returned hashes
    for line in response.text.splitlines():
        parts = line.split(":")

        if len(parts) != 2:
            continue

        hash_suffix, count = parts

        if hash_suffix == suffix:
            return int(count)

    return 0