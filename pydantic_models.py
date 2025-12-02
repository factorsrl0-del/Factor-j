from pydantic import BaseModel, HttpUrl, Field
from datetime import datetime
from typing import Literal, List, Optional

class ProductRow(BaseModel):
    rank: int
    title: str
    brand: str
    availability: str
    price_min: int          # centesimi
    price_max: int
    currency: str = "EUR"
    gtins: List[str]
    country: str = "IT"

class Offer(BaseModel):
    marketplace: Literal["google", "ebay", "amazon"]
    seller_name: str
    seller_url: HttpUrl
    product_url: HttpUrl
    price_cents: int
    shipping_cents: int
    total_cents: int
    availability: str
    condition: Literal["new", "refurbished", "open_box", "used"]
    scraped_at: datetime

class PriceStats(BaseModel):
    min: int
    p25: int
    median: int
    p75: int
    max: int
    vs_msrp: Optional[float] = None # % rispetto price_max CSV

class SWOT(BaseModel):
    strengths: List[str]
    weaknesses: List[str]
    opportunities: List[str]
    threats: List[str]

class ProductReport(BaseModel):
    gtin: str
    title: str
    brand: str
    ranked_offers: List[Offer]
    stats: PriceStats
    swot: SWOT
    generated_at: datetime
