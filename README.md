# 🧩 FASTAPI Lab — Five Routes (No Python Types)

Build five routes **without** using Python type hints or Pydantic models. Manually parse and validate inputs.

---

## 🚀 Setup & Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
Docs: http://127.0.0.1:8000/docs

---

## ✅ TODOs
1. **`GET /echo/{text}`** — repeat text `times` (1–10)  
2. **`GET /sum?nums=1,2,3`** — CSV to floats; return sum (400 on bad input)  
3. **`POST /normalize`** — body: `{text, lower=true, strip=true}`; return normalized + length  
4. **`GET /items/{category}/{item_id}`** — category in {books,games,tools}, item_id>=1, optional `include_meta`  
5. **`POST /stats`** — body: `{values: [...]}`; return count/mean/median/stdev (population; None if n=1)

---

## 🧪 Quick Tests (curl)
```bash
# Echo
curl "http://127.0.0.1:8000/echo/hi?times=3"

# Sum
curl "http://127.0.0.1:8000/sum?nums=1,2,3.5,-4"

# Normalize
curl -X POST "http://127.0.0.1:8000/normalize" -H "Content-Type: application/json" -d '{"text":"  HeLLo  ", "lower": true, "strip": true}'

# Items
curl "http://127.0.0.1:8000/items/books/42?include_meta=true"

# Stats
curl -X POST "http://127.0.0.1:8000/stats" -H "Content-Type: application/json" -d '{"values":[1,2,3,4,5]}'
```

---

## 🧠 Answers by TODO

### ✅ TODO (1) — `GET /echo/{text}`
```python
@app.get("/echo/{text}")
def echo_text(text, times=None):
    if times is None or str(times).strip() == "":
        times_int = 1
    else:
        try:
            times_int = int(times)
        except ValueError:
            raise HTTPException(status_code=400, detail="times must be an integer")
    if times_int < 1 or times_int > 10:
        raise HTTPException(status_code=400, detail="times must be between 1 and 10")
    return {"result": " ".join([text] * times_int)}
```

### ✅ TODO (2) — `GET /sum`
```python
@app.get("/sum")
def sum_nums(nums=None):
    if not nums:
        raise HTTPException(status_code=400, detail="nums is required")
    parts = [p for p in nums.split(",") if p != ""]
    values = []
    for p in parts:
        try:
            values.append(float(p))
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid number in nums")
    return {"sum": float(sum(values))}
```

### ✅ TODO (3) — `POST /normalize`
```python
@app.post("/normalize")
async def normalize_text(request: Request):
    body = await request.json()
    text = body.get("text")
    if text is None or str(text) == "":
        raise HTTPException(status_code=400, detail="text is required")
    lower = body.get("lower", True)
    strip = body.get("strip", True)
    out = text
    if strip:
        out = out.strip()
    if lower:
        out = out.lower()
    return {"normalized": out, "length": len(out)}
```

### ✅ TODO (4) — `GET /items/{category}/{item_id}`
```python
def _parse_bool(v):
    if v is None:
        return False
    s = str(v).strip().lower()
    return s in ("1", "true", "yes", "y", "on")

@app.get("/items/{category}/{item_id}")
def get_item(category, item_id, include_meta=None):
    allowed = {"books": "Book", "games": "Game", "tools": "Tool"}
    if category not in allowed:
        raise HTTPException(status_code=404, detail="Unknown category")
    try:
        iid = int(item_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="item_id must be an integer")
    if iid < 1:
        raise HTTPException(status_code=400, detail="item_id must be >= 1")
    inc = _parse_bool(include_meta)
    base = {"category": category, "item_id": iid, "name": f"{allowed[category]}-{iid}"}
    if inc:
        base["meta"] = {"source": "lab", "version": "v1"}
    return base
```

### ✅ TODO (5) — `POST /stats`
```python
@app.post("/stats")
async def stats(request: Request):
    import math
    body = await request.json()
    values = body.get("values")
    if not isinstance(values, list) or len(values) == 0:
        raise HTTPException(status_code=400, detail="values must be a non-empty list")
    arr = []
    for v in values:
        try:
            arr.append(float(v))
        except (TypeError, ValueError):
            raise HTTPException(status_code=400, detail="values must be numbers")
    n = len(arr)
    mean = sum(arr) / n
    sorted_vals = sorted(arr)
    mid = n // 2
    if n % 2 == 1:
        median = sorted_vals[mid]
    else:
        median = (sorted_vals[mid - 1] + sorted_vals[mid]) / 2.0
    if n == 1:
        stdev = None
    else:
        var = sum((x - mean) ** 2 for x in arr) / n  # population variance
        stdev = math.sqrt(var)
    return {"count": n, "mean": mean, "median": median, "stdev": stdev}
```
