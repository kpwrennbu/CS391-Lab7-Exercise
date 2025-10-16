from fastapi import FastAPI, HTTPException, Request

app = FastAPI(title="FASTAPI Lab: Five Routes (No Types)", version="1.0.0")

# Healthcheck (done for you)
@app.get("/")
def health():
    return {"status": "ok"}

# ---------- Routes (fill these) ----------

# TODO(1): GET /echo/{text}
# Behavior:
#   - Path: text (string)
#   - Query: times (default 1). Must be an integer in [1, 10].
#   - Return: {"result": "<text repeated times separated by space>"}
@app.get("/echo/{text}")
def echo_text(text, times=None):
    # 1) parse times (default 1)
    # 2) validate range 1..10
    # 3) build the repeated string
    return {"result": text}


# TODO(2): GET /sum
# Behavior:
#   - Query param: nums: comma-separated numbers, e.g. "1,2,3.5,-4"
#   - Parse to floats and return the sum.
#   - On invalid input, raise HTTPException(status_code=400, detail="Invalid number in nums")
#   - Return: {"sum": <float>}
@app.get("/sum")
def sum_nums(nums=None):
    # 1) ensure nums provided
    # 2) split by "," and convert to floats
    # 3) handle errors -> raise 400
    return {"sum": 0.0}


# TODO(3): POST /normalize
# Behavior:
#   - Body JSON: {"text": str, "lower": bool (default True), "strip": bool (default True)}
#   - If strip -> text.strip()
#   - If lower -> text.lower()
#   - Return: {"normalized": <text>, "length": <len(text)>}
@app.post("/normalize")
async def normalize_text(request: Request):
    # 1) body = await request.json()
    # 2) extract fields with defaults
    # 3) apply transforms
    return {"normalized": "", "length": 0}


# TODO(4): GET /items/{category}/{item_id}
# Behavior:
#   - category must be one of: books, games, tools  (otherwise 404)
#   - item_id must be an integer >= 1  (otherwise 400)
#   - Query: include_meta (optional, truthy values: "1","true","yes")
#   - Base return: {"category": category, "item_id": int, "name": "<Category>-<id>"}
#   - If include_meta: add {"meta": {"source":"lab","version":"v1"}}
@app.get("/items/{category}/{item_id}")
def get_item(category, item_id, include_meta=None):
    # 1) validate category
    # 2) parse/validate item_id int >= 1
    # 3) parse include_meta to boolean
    # 4) build response with optional meta
    return {"category": category, "item_id": 0, "name": "TBD"}


# TODO(5): POST /stats
# Behavior:
#   - Body JSON: {"values": [numbers...]}
#   - Compute: count, mean, median, population stdev
#   - If only one value -> stdev = None
#   - Return: {"count": int, "mean": float, "median": float, "stdev": float|None}
@app.post("/stats")
async def stats(request: Request):
    # 1) body = await request.json(), get 'values' list
    # 2) validate non-empty and numeric
    # 3) compute mean, median, stdev (population)
    return {"count": 0, "mean": 0.0, "median": 0.0, "stdev": None}
