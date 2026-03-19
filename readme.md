# URL Shortener

## About the Project

This is a simple URL Shortener built using Python.
The idea is straightforward — take a long URL and generate a short code for it, which can later be used to retrieve the original URL.

While the core functionality is simple, I’ve also added a few practical features like expiry handling and click tracking to make it closer to a real-world system.

---

## What it does

* Converts long URLs into short codes
* Redirects using the short code
* Tracks how many times a link is accessed
* Supports expiry for links

---

## How it works

Whenever a new URL is created:

* A random 6-character code is generated
* That code is mapped to the original URL
* The data is stored in a JSON file

When the short code is used:

* The system checks if it exists
* Verifies whether it has expired
* Returns the original URL and updates the click count

---

## Project Structure

```
url_shortener/
│
├── url_shortener.py      # Core logic
├── utils.py              # File read/write helpers
├── db.json               # Stores data (auto-created)
├── main.py               # For testing
└── README.md
```

---

## Example Usage

### Create Short URL

Input:

```
{
  "url": "https://example.com",
  "expiry_days": 7
}
```

Output:

```
{
  "short_url": "abc123"
}
```

---

### Redirect

Input:

```
{
  "code": "abc123"
}
```

Output:

```
{
  "url": "https://example.com"
}
```

---

### Get Stats

Input:

```
{
  "code": "abc123"
}
```

Output:

```
{
  "url": "...",
  "created_at": "...",
  "expiry": "...",
  "clicks": 5
}
```
