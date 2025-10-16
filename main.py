from fastapi import FastAPI, HTTPException, Request

app = FastAPI(title="FASTAPI Lab: Five Routes (No Types)", version="1.0.0")

@app.get("/")
def health():
    return {"status": "ok"}

def _parse_bool(v):
    if v is None:
        return False
    s = str(v).strip().lower()
    return s in ("1", "true", "yes", "y", "on")

@app.get("/echo/{text}")
def echo_text(text, times=None):
    # default times=1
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

@app.get("/items/{category}/{item_id}")
def get_item(category, item_id, include_meta=None):
    allowed = {"books": "Book", "games": "Game", "tools": "Tool"}
    if category not in allowed:
        raise HTTPException(status_code=404, detail="Unknown category")
    # parse/validate item_id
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

@app.post("/stats")
async def stats(request: Request):
    import math
    body = await request.json()
    values = body.get("values")
    if not isinstance(values, list) or len(values) == 0:
        raise HTTPException(status_code=400, detail="values must be a non-empty list")
    # coerce to floats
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
