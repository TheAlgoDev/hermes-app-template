import json


def health(name):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Application name is required")
    return {"app": name.strip(), "status": "ok"}


if __name__ == "__main__":
    print(json.dumps(health("hermes")))
