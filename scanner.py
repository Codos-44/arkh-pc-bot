from dataclasses import dataclass

MIN_PC_PROFIT = 10000

CATEGORIES = [
    "Игровые компьютеры",
    "Видеокарты",
    "Процессоры",
    "Материнские платы",
    "Оперативная память",
    "Блоки питания",
    "Корпуса",
    "HDD",
    "SSD",
]

@dataclass
class Listing:
    title: str
    price: int
    url: str
    category: str

def calculate_profit(buy_price, resale_price, expenses=0):
    return resale_price - buy_price - expenses

def is_profitable_pc(buy_price, resale_price, expenses=0):
    profit = calculate_profit(
        buy_price,
        resale_price,
        expenses
    )
    return profit >= MIN_PC_PROFIT

def format_listing(listing):
    return (
        f"🔎 {listing.title}\n"
        f"💰 Цена: {listing.price:,} ₽\n"
        f"📦 Категория: {listing.category}\n"
        f"🔗 {listing.url}"
    )
