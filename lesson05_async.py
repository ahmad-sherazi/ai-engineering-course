import asyncio
import time
import httpx

BASE_URL = "https://jsonplaceholder.typicode.com"

async def slow_task(name: str, seconds: int) -> str:
    print(f"{name} shuru")
    await asyncio.sleep(seconds)
    print(f"{name} khatam")
    return name

async def run_one_by_one() -> None:
    start = time.perf_counter()
    await slow_task("Chai", 2)
    await slow_task("Roti", 2)
    await slow_task("Salan", 2)
    print(f"Ek ek karke: {time.perf_counter() - start:.1f} second")

async def run_together() -> None:
    start = time.perf_counter()
    results = await asyncio.gather(
        slow_task("Chai", 2),
        slow_task("Roti", 2),
        slow_task("Salan", 2),
    )
    print(results)
    print(f"Saath saath: {time.perf_counter() - start:.1f} second")

async def fetch_user(client: httpx.AsyncClient, user_id: int) -> dict | None:
    try:
        response = await client.get(f"{BASE_URL}/users/{user_id}")
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        print(f"User {user_id}: server ne der laga di (timeout).")
    except httpx.HTTPStatusError as e:
        print(f"User {user_id}: server ne error diya: {e}")
    except httpx.RequestError as e:
        print(f"User {user_id}: network ka masla: {e}")
    return None

async def fetch_todo(client: httpx.AsyncClient, todo_id: int) -> dict | None:
    try:
        response = await client.get(f"{BASE_URL}/todos/{todo_id}")
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        print(f"User {todo_id}: server ne der laga di (timeout).")
    except httpx.HTTPStatusError as e:
        print(f"User {todo_id}: server ne error diya: {e}")
    except httpx.RequestError as e:
        print(f"User {todo_id}: network ka masla: {e}")
    return None

async def fetch_many_todos(todo_ids: list[int]) -> list[dict | None]:
    async with httpx.AsyncClient(timeout=30) as client:
        tasks = [fetch_todo(client, tid) for tid in todo_ids]
        return await asyncio.gather(*tasks)

async def fetch_many_users(user_ids: list[int]) -> list[dict | None]:
    async with httpx.AsyncClient(timeout=30) as client:
        tasks = [fetch_user(client, uid) for uid in user_ids]
        return await asyncio.gather(*tasks)    

async def main() -> None:
    print("--- Ek ek karke ---")
    await run_one_by_one()

    print("--- Saath saath ---")
    await run_together()

    print("--- Asli API (5 users ek saath) ---")
    start = time.perf_counter()
    users = await fetch_many_users([1, 2, 3, 4, 5])
    for user in users:
        if user:
            print(user["id"], user["name"])
    print(f"Total: {time.perf_counter() - start:.1f} second")

    print("--- Asli API (5 todos ek saath) ---")
    start = time.perf_counter()
    todos = await fetch_many_todos([1, 2, 9999, 4, 5])
    for todo in todos:
        if todo:
            print(todo["id"], todo["title"])
    print(f"Total: {time.perf_counter() - start:.1f} second")
 

if __name__ == "__main__":
    asyncio.run(main())   
