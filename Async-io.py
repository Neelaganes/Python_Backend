import asyncio
import time
from fastapi import FastAPI

app = FastAPI()


def get_product():
    time.sleep(2)
    return {"id": 1, "name": "Wireless Headphones", "price": 99.99}


def get_stock():
    time.sleep(2)
    return {"product_id": 1, "in_stock": True, "quantity": 42}


def get_reviews():
    time.sleep(2)
    return {
        "product_id": 1,
        "rating": 4.5,
        "reviews": ["Great sound quality!", "Very comfortable to wear."],
    }


async def get_product_async():
    await asyncio.sleep(2)
    return {"id": 1, "name": "Wireless Headphones", "price": 99.99}


async def get_stock_async():
    await asyncio.sleep(2)
    return {"product_id": 1, "in_stock": True, "quantity": 42}


async def get_reviews_async():
    await asyncio.sleep(2)
    return {
        "product_id": 1,
        "rating": 4.5,
        "reviews": ["Great sound quality!", "Very comfortable to wear."],
    }


@app.get("/products/sync")
def products_sync():
    start = time.perf_counter()

    product = get_product()
    stock = get_stock()
    reviews = get_reviews()

    total_time = round(time.perf_counter() - start, 2)

    return {
        "mode": "sync",
        "total_time": total_time,
        "data": {
            "product": product,
            "stock": stock,
            "reviews": reviews,
        },
    }


@app.get("/products/async")
async def products_async():
    start = time.perf_counter()

    product, stock, reviews = await asyncio.gather(
        get_product_async(),
        get_stock_async(),
        get_reviews_async(),
    )

    total_time = round(time.perf_counter() - start, 2)

    return {
        "mode": "async",
        "total_time": total_time,
        "data": {
            "product": product,
            "stock": stock,
            "reviews": reviews,
        },
    }
